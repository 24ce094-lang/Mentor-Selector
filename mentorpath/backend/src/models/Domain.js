import mongoose from 'mongoose';

const resourceSchema = new mongoose.Schema({
  name: { type: String, required: true },
  platform: { type: String, required: true },
  link: { type: String, required: true }
});

const roadmapStepSchema = new mongoose.Schema({
  title: { type: String, required: true },
  description: { type: String, required: true },
  resources: [resourceSchema]
});

const domainSchema = new mongoose.Schema({
  name: { type: String, required: true, unique: true },
  description: { type: String, required: true },
  introduction: { type: String },
  roadmap: [roadmapStepSchema],
  current_trends: [String],
  future_scope: { type: String },
  job_roles: [String],
  prerequisites: [String],
  createdAt: { type: Date, default: Date.now },
  updatedAt: { type: Date, default: Date.now }
});

// Update the updatedAt field on save
domainSchema.pre('save', function(next) {
  this.updatedAt = Date.now();
  next();
});

export const Domain = mongoose.model('Domain', domainSchema);

