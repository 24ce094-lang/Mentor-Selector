import mongoose from 'mongoose';

const userSchema = new mongoose.Schema({
  firstName: { type: String, required: true },
  lastName: { type: String, required: true },
  email: { type: String, required: true, unique: true },
  password: { type: String, required: true },
  role: { 
    type: String, 
    enum: ['student', 'mentor', 'admin'], 
    default: 'student' 
  },
  profilePicture: { type: String },
  bio: { type: String },
  phone: { type: String },
  experience: { type: Number, default: 0 },
  certifications: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Certification' }],
  roadmaps: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Roadmap' }],
  courses: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Course' }],
  mentors: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  isVerified: { type: Boolean, default: false },
  isActive: { type: Boolean, default: true },
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const User = mongoose.model('User', userSchema);
