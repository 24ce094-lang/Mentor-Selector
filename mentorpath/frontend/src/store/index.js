import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import domainReducer from './slices/domainSlice';
import courseReducer from './slices/courseSlice';
import mentorReducer from './slices/mentorSlice';
import certificationReducer from './slices/certificationSlice';
import searchReducer from './slices/searchSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    domain: domainReducer,
    course: courseReducer,
    mentor: mentorReducer,
    certification: certificationReducer,
    search: searchReducer
  }
});

export default store;
