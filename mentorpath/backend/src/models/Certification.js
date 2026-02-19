import mongoose from 'mongoose';

const certificationSchema = new mongoose.Schema({
  title: { type: String, required: true },
  provider: { type: String, required: true },
  description: { type: String },
  skills: [String],
  duration: { type: String },
  cost: { type: Number },
  prerequisites: [String],
  level: { type: String, enum: ['beginner', 'intermediate', 'advanced'] },
  imageUrl: { type: String },
  externalUrl: { type: String },
  earnings: { type: Number },
  demand: { type: String, enum: ['low', 'medium', 'high'] },
  earners: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const Certification = mongoose.model('Certification', certificationSchema);
