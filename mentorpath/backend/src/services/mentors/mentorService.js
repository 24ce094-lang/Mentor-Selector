import Mentor from '../../models/MentorEnhanced.js';
import mongoose from 'mongoose';
import { indexDocument } from '../search/opensearchSync.service.js';

export async function listMentors(query = {}, opts = {}) {
  // If no institution filter, aggregate from all IIT collections
  if (!query.institution) {
    const iitCollections = [
      'iit_bombay', 'iit_roorkee', 'iit_gandhinagar', 'iit_indore', 'iit_kanpur', 
      'iit_jammu', 'iit_ropar', 'iit_bhubaneswar', 'iit_ism_dhanbad', 'iit_tirupati'
    ];
    const allMentors = [];
    for (const collName of iitCollections) {
      try {
        const coll = mongoose.connection.db.collection(collName);
        const docs = await coll.find(query).limit(opts.limit || 50).toArray();
        allMentors.push(...docs);
      } catch (e) {
        console.warn(`Error fetching from ${collName}:`, e.message);
      }
    }
    return allMentors.slice(0, opts.limit || 50);
  } else {
    // If institution specified, use the specific collection
    const collName = query.institution.toLowerCase().replace(/[^a-z]/g, '_');
    try {
      const coll = mongoose.connection.db.collection(collName);
      return await coll.find(query).limit(opts.limit || 50).toArray();
    } catch (e) {
      return [];
    }
  }
}

export async function getMentorById(id) {
  return Mentor.findById(id).lean();
}

export async function upsertMentor(data) {
  const query = data.profile_url ? { profile_url: data.profile_url } : { name: data.name, institution: data.institution };
  const doc = await Mentor.findOneAndUpdate(query, { $set: data }, { upsert: true, new: true });
  try { await indexDocument(doc._id, doc); } catch (e) { console.warn('Index error', e); }
  return doc;
}

export const mentorService = {
  getMentors: listMentors,
  getMentorById: getMentorById,
  upsertMentor: upsertMentor,

  requestMentor: async (userId, mentorId) => {
    // Implementation
  },

  getMentorReviews: async (mentorId) => {
    // Implementation
  }
};
