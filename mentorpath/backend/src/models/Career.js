import mongoose from 'mongoose';

const careerSchema = new mongoose.Schema({
  title: { type: String, required: true },
  description: { type: String },
  industry: { type: String, required: true },
  salary: { min: Number, max: Number },
  demand: { type: String, enum: ['low', 'medium', 'high'] },
  skills: [String],
  roadmaps: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Roadmap' }],
  mentors: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const Career = mongoose.model('Career', careerSchema);
