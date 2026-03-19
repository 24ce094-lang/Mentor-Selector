import { mentorService } from '../../services/mentors/mentorService.js';
import { reindexAll } from '../../services/search/opensearchSync.service.js';

export async function list(req, res) {
  try {
    const { institution, limit } = req.query || {};
    const query = {};
    if (institution) query.institution = institution;
    const docs = await mentorService.getMentors(query, { limit: limit ? Number(limit) : 200 });
    res.json(docs);
  } catch (e) { res.status(500).json({ error: e.message }); }
}

export async function get(req, res) {
  try {
    const doc = await mentorService.getMentorById(req.params.id);
    if (!doc) return res.status(404).end();
    res.json(doc);
  } catch (e) { res.status(500).json({ error: e.message }); }
}

export async function reindex(req, res) {
  try {
    // load all mentors and call reindex
    const mentors = await mentorService.getMentors({}, { limit: 10000 });
    const result = await reindexAll(mentors);
    res.json({ ok: true, result: result && result.body ? result.body : result });
  } catch (e) { res.status(500).json({ error: e.message }); }
}

export const mentorController = {
  getAllMentors: list,
  getMentorById: get,
  reindexMentors: reindex,

  requestMentor: async (req, res) => {
    try {
      res.json({ message: 'Request mentor' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  rateMentor: async (req, res) => {
    try {
      res.json({ message: 'Rate mentor' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
};
