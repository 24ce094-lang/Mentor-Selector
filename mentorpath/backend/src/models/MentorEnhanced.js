import mongoose from 'mongoose';

const mentorSchema = new mongoose.Schema({
  institution: { type: String, index: true },
  name: { type: String, required: true, index: true },
  title: String,
  designation: String,
  email: { type: String, lowercase: true, index: true },
  profile_url: String,
  image: String,
  bio: String,
  domains: [String],
  expertise: [String],
  experience_years: Number,
  rating: { type: Number, default: 0 },
  source: String,
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

mentorSchema.index({ name: 'text', bio: 'text', expertise: 'text', domains: 'text' });

export default mongoose.model('MentorEnhanced', mentorSchema, 'mentors');
