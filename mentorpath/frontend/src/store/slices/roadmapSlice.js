import { createSlice } from '@reduxjs/toolkit';

const roadmapSlice = createSlice({
  name: 'roadmap',
  initialState: {
    roadmaps: [],
    selectedRoadmap: null,
    userRoadmaps: [],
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
      state.roadmaps = action.payload;
    },
    enrollSuccess: (state, action) => {
      state.userRoadmaps.push(action.payload);
    }
  }
});

export const { fetchStart, fetchSuccess, enrollSuccess } = roadmapSlice.actions;
export default roadmapSlice.reducer;
