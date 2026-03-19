import Mentor from '../../models/MentorEnhanced.js';
import { indexDocument } from '../search/opensearchSync.service.js';

export async function listMentors(query = {}, opts = {}) {
  const limit = Number(opts.limit || 50);
  return Mentor.find(query).limit(limit).lean();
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
