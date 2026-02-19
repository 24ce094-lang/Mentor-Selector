import { createSlice } from '@reduxjs/toolkit';

const mentorSlice = createSlice({
  name: 'mentor',
  initialState: {
    mentors: [],
    selectedMentor: null,
    userMentors: [],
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
      state.mentors = action.payload;
    },
    requestSuccess: (state, action) => {
      state.userMentors.push(action.payload);
    }
  }
});

export const { fetchStart, fetchSuccess, requestSuccess } = mentorSlice.actions;
export default mentorSlice.reducer;
