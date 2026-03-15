import { Client } from '@opensearch-project/opensearch';

const opensearchUrl = process.env.OPENSEARCH_URL || 'http://localhost:9200';
const indexName = process.env.OPENSEARCH_INDEX || 'mentors';

const client = new Client({ node: opensearchUrl });

export async function ensureIndex() {
  const exists = await client.indices.exists({ index: indexName });
  if (!exists.body) {
    await client.indices.create({
      index: indexName, body: {
        mappings: {
          properties: {
            name: { type: 'text' },
            institution: { type: 'keyword' },
            bio: { type: 'text' },
            expertise: { type: 'text' }
          }
        }
      }
    });
    console.log('Created OpenSearch index', indexName);
  }
}

export async function indexDocument(id, doc) {
  await ensureIndex();
  return client.index({ index: indexName, id: String(id), body: doc });
}

export async function reindexAll(mentorDocs) {
  await ensureIndex();
  const ops = [];
  for (const m of mentorDocs) {
    const id = m._id || (m.profile_url || (m.name + '-' + m.institution));
    ops.push({ index: { _index: indexName, _id: String(id) } });
    ops.push(m);
  }
  if (ops.length) {
    return client.bulk({ refresh: true, body: ops });
  }
  return null;
}
