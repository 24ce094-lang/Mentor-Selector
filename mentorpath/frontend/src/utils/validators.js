export const validateEmail = (email) => {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email);
};

export const validatePassword = (password) => {
  return password.length >= 8;
};

export const validateForm = (values, rules) => {
  const errors = {};
  Object.keys(rules).forEach(field => {
    const value = values[field];
    const fieldRules = rules[field];
    
    if (fieldRules.required && !value) {
      errors[field] = `${field} is required`;
    }
    
    if (fieldRules.email && !validateEmail(value)) {
      errors[field] = 'Invalid email address';
    }
    
    if (fieldRules.minLength && value.length < fieldRules.minLength) {
      errors[field] = `Minimum length is ${fieldRules.minLength}`;
    }
  });
  
  return errors;
};
