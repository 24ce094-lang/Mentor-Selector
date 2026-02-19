import mongoose from 'mongoose';

const roadmapSchema = new mongoose.Schema({
  title: { type: String, required: true },
  description: { type: String },
  career: { type: mongoose.Schema.Types.ObjectId, ref: 'Career' },
  duration: { type: String },
  difficulty: { type: String, enum: ['beginner', 'intermediate', 'advanced'] },
  steps: [{
    order: Number,
    title: String,
    description: String,
    courses: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Course' }]
  }],
  enrolledUsers: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const Roadmap = mongoose.model('Roadmap', roadmapSchema);
