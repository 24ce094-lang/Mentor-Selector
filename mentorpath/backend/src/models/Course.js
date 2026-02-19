import mongoose from 'mongoose';

const courseSchema = new mongoose.Schema({
  title: { type: String, required: true },
  description: { type: String },
  provider: { type: String },
  duration: { type: String },
  level: { type: String, enum: ['beginner', 'intermediate', 'advanced'] },
  price: { type: Number },
  rating: { type: Number, default: 0 },
  students: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  modules: [{ title: String, lessons: [String] }],
  prerequisites: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Course' }],
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const Course = mongoose.model('Course', courseSchema);
