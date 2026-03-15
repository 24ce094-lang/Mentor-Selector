import { createSlice } from '@reduxjs/toolkit';

const domainSlice = createSlice({
  name: 'domain',
  initialState: {
    domains: [],
    selectedDomain: null,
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
      state.domains = action.payload;
    },
    fetchFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    selectDomain: (state, action) => {
      state.selectedDomain = action.payload;
    },
    setFilters: (state, action) => {
      state.filters = action.payload;
    }
  }
});

export const { fetchStart, fetchSuccess, fetchFailure, selectDomain, setFilters } = domainSlice.actions;
export default domainSlice.reducer;
