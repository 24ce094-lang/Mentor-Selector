import { Client } from '@opensearch-project/opensearch';
import mongoose from 'mongoose';

// Initialize OpenSearch client
const client = new Client({
    node: process.env.OPENSEARCH_NODE || 'http://localhost:9200',
    ssl: { rejectUnauthorized: false }
});

const OPENSEARCH_INDEX = process.env.OPENSEARCH_INDEX || 'mentors';

export const mentorSearchService = {
    /**
     * Search mentors using OpenSearch and fetch full documents from MongoDB
     * @param {Object} queryParams - Search parameters like q, institute, limit
     * @returns {Array} List of full mentor documents
     */
    searchMentors: async (queryParams) => {
        const { q, institute, limit = 20 } = queryParams;

        // 1. Build OpenSearch query
        const must = [];

        if (q) {
            must.push({
                multi_match: {
                    query: q,
                    fields: ['name^3', 'expertise^2', 'domain', 'bio', 'designation'],
                    fuzziness: 'AUTO'
                }
            });
        }

        if (institute) {
            must.push({
                match: {
                    institution: institute
                }
            });
        }

        // Default to a match_all if no query terms are provided
        const query = must.length > 0 ? { bool: { must } } : { match_all: {} };

        try {
            // 2. Query OpenSearch for mentor_ids
            const response = await client.search({
                index: OPENSEARCH_INDEX,
                body: {
                    query,
                    size: parseInt(limit)
                }
            });

            const hits = response.body.hits.hits;

            if (hits.length === 0) {
                // If OpenSearch returns no hits, fall back to MongoDB so the UI still works
                const Mentor = (await import('../../models/MentorEnhanced.js')).default;
                const mongoQuery = {};
                if (q) {
                    mongoQuery.$or = [
                        { name: { $regex: q, $options: 'i' } },
                        { bio: { $regex: q, $options: 'i' } },
                        { expertise: { $in: [new RegExp(q, 'i')] } },
                        { domain: { $regex: q, $options: 'i' } }
                    ];
                }
                if (institute) {
                    mongoQuery.institution = { $regex: institute, $options: 'i' };
                }
                return await Mentor.find(mongoQuery).limit(parseInt(limit)).lean();
            }

            // 3. Extract mentor IDs and rank metadata
            const searchResults = hits.map(hit => ({
                id: hit._source.mentor_id,
                score: hit._score,
                institution: hit._source.institution
            }));

            const mentorIds = searchResults.map(item => new mongoose.Types.ObjectId(item.id));

            // 4. Fetch full profiles from MongoDB
            // We check multiple collections based on how scraper stores them: generic "mentors" and institution-specific collections
            const db = mongoose.connection.db;

            const uniqueInstitutes = [...new Set(searchResults.map(item => item.institution))];
            let collectionNames = ['mentors'];
            uniqueInstitutes.forEach(inst => {
                if (inst) {
                    collectionNames.push(inst.toLowerCase().replace(/ /g, "_"));
                }
            });
            // Deduplicate
            collectionNames = [...new Set(collectionNames)];

            let fullMentorsMap = new Map();

            // Fetch from possible collections
            for (const colName of collectionNames) {
                try {
                    const docs = await db.collection(colName).find({
                        _id: { $in: mentorIds }
                    }).toArray();

                    docs.forEach(doc => {
                        fullMentorsMap.set(doc._id.toString(), doc);
                    });
                } catch (e) {
                    // Collection might not exist, ignore
                }
            }

            // 5. Merge, rank and return
            const finalRankedMentors = searchResults
                .map(result => fullMentorsMap.get(result.id))
                .filter(doc => doc !== undefined && doc !== null); // remove any missing docs

            return finalRankedMentors;

        } catch (error) {
            console.error('OpenSearch request failed:', error);
            // Fallback to MongoDB search
            console.log('Falling back to MongoDB search');
            const Mentor = (await import('../../models/MentorEnhanced.js')).default;
            
            let query = {};
            if (q) {
                query = {
                    $or: [
                        { name: { $regex: q, $options: 'i' } },
                        { bio: { $regex: q, $options: 'i' } },
                        { expertise: { $in: [new RegExp(q, 'i')] } },
                        { domain: { $regex: q, $options: 'i' } }
                    ]
                };
            }
            if (institute) {
                query.institution = { $regex: institute, $options: 'i' };
            }
            
            const results = await Mentor.find(query).limit(parseInt(limit)).lean();
            return results;
        }
    }
};
