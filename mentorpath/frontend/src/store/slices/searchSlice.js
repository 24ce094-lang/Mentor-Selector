import { createSlice } from '@reduxjs/toolkit';

const searchSlice = createSlice({
  name: 'search',
  initialState: {
    results: [],
    query: '',
    filters: {},
    loading: false,
    error: null
  },
  reducers: {
    searchStart: (state, action) => {
      state.query = action.payload;
      state.loading = true;
      state.error = null;
    },
    searchSuccess: (state, action) => {
      state.loading = false;
      state.results = action.payload;
    },
    searchFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    setFilters: (state, action) => {
      state.filters = action.payload;
    }
  }
});

export const { searchStart, searchSuccess, searchFailure, setFilters } = searchSlice.actions;
export default searchSlice.reducer;
