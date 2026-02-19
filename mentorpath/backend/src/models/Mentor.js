import mongoose from 'mongoose';

const mentorSchema = new mongoose.Schema({
  userId: { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: true },
  expertise: [String],
  rating: { type: Number, default: 0 },
  hourlyRate: { type: Number },
  availability: [{
    day: String,
    startTime: String,
    endTime: String
  }],
  mentees: [{ type: mongoose.Schema.Types.ObjectId, ref: 'User' }],
  reviews: [{
    userId: mongoose.Schema.Types.ObjectId,
    rating: Number,
    comment: String,
    date: { type: Date, default: Date.now }
  }],
  certifications: [String],
  yearsOfExperience: { type: Number },
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

export const Mentor = mongoose.model('Mentor', mentorSchema);
