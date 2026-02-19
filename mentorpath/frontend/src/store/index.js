import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import careerReducer from './slices/careerSlice';
import roadmapReducer from './slices/roadmapSlice';
import courseReducer from './slices/courseSlice';
import mentorReducer from './slices/mentorSlice';
import certificationReducer from './slices/certificationSlice';
import searchReducer from './slices/searchSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    career: careerReducer,
    roadmap: roadmapReducer,
    course: courseReducer,
    mentor: mentorReducer,
    certification: certificationReducer,
    search: searchReducer
  }
});

export default store;
