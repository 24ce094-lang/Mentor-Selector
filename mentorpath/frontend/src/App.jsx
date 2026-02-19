import React from 'react';
import { Provider } from 'react-redux';
import store from './store';
import AppRoutes from './routes/AppRoutes';
import Header from './components/common/Header';
import Footer from './components/common/Footer';
import './styles/index.css';

function App() {
  const [user, setUser] = React.useState(null);

  const handleLogout = () => {
    setUser(null);
    localStorage.removeItem('token');
  };

  return (
    <Provider store={store}>
      <div className="app">
        <Header user={user} onLogout={handleLogout} />
        <AppRoutes />
        <Footer />
      </div>
    </Provider>
  );
}

export default App;
