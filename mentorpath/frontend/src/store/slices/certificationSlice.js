import { createSlice } from '@reduxjs/toolkit';

const certificationSlice = createSlice({
  name: 'certification',
  initialState: {
    certifications: [],
    selectedCertification: null,
    earnedCertifications: [],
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
      state.certifications = action.payload;
    },
    earnSuccess: (state, action) => {
      state.earnedCertifications.push(action.payload);
    }
  }
});

export const { fetchStart, fetchSuccess, earnSuccess } = certificationSlice.actions;
export default certificationSlice.reducer;
