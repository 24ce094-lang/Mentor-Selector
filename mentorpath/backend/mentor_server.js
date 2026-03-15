require('dotenv').config();
const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');

const mentorsRoutes = require('./src/routes/mentors.routes');

const MONGO_URL = process.env.MONGO_URL || 'mongodb://localhost:27017/mentorpath';
const PORT = process.env.MENTOR_PORT || 5600;

async function start() {
  await mongoose.connect(MONGO_URL, { useNewUrlParser: true, useUnifiedTopology: true });
  console.log('Connected to MongoDB', MONGO_URL);

  const app = express();
  app.use(cors());
  app.use(express.json());

  app.use('/api/mentors', mentorsRoutes);

  app.get('/health', (req, res) => res.json({ ok: true }));

  app.listen(PORT, () => console.log('Mentor server listening on', PORT));
}

start().catch(e => { console.error(e); process.exit(1); });
