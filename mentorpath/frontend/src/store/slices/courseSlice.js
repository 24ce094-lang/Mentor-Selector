import { createSlice } from '@reduxjs/toolkit';

const courseSlice = createSlice({
  name: 'course',
  initialState: {
    courses: [],
    selectedCourse: null,
    enrolledCourses: [],
    loading: false,
    error: null
  },
  reducers: {
    fetchStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchSuccess: (state, action) => {
      state.loading = false;
      state.courses = action.payload;
    },
    enrollSuccess: (state, action) => {
      state.enrolledCourses.push(action.payload);
    }
  }
});

export const { fetchStart, fetchSuccess, enrollSuccess } = courseSlice.actions;
export default courseSlice.reducer;
