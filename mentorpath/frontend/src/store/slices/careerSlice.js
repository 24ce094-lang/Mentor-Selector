import { createSlice } from '@reduxjs/toolkit';

const careerSlice = createSlice({
  name: 'career',
  initialState: {
    careers: [],
    selectedCareer: null,
    loading: false,
    error: null,
    filters: {}
  },
  reducers: {
    fetchStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchSuccess: (state, action) => {
      state.loading = false;
      state.careers = action.payload;
    },
    fetchFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    selectCareer: (state, action) => {
      state.selectedCareer = action.payload;
    },
    setFilters: (state, action) => {
      state.filters = action.payload;
    }
  }
});

export const { fetchStart, fetchSuccess, fetchFailure, selectCareer, setFilters } = careerSlice.actions;
export default careerSlice.reducer;
