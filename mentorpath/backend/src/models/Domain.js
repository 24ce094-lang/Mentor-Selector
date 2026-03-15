import mongoose from 'mongoose';

const domainSchema = new mongoose.Schema({
  title: { type: String, required: true },
  description: { type: String },
  industry: { type: String, required: true },
  salary: { min: Number, max: Number },
  demand: { type: String, enum: ['low', 'medium', 'high'] },
  skills: [String],
  mentors: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const Domain = mongoose.model('Domain', domainSchema);
