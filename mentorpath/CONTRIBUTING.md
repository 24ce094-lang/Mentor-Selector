# Contributing to MentorPath

First off, thank you for considering contributing to MentorPath! It's people like you that make MentorPath such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to support@mentorpath.com.

---

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots and animated GIFs if possible**
* **Include your environment details** (OS, Node.js version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and expected behavior**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Follow the styleguides
* Include appropriate test cases
* Update documentation as needed
* End all files with a newline

---

## Styleguides

### Git Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line
* Consider starting the commit message with an applicable emoji:
  * 🎨 `:art:` - Improve structure/format
  * ⚡ `:zap:` - Improve performance
  * 🔥 `:fire:` - Remove code/files
  * 🐛 `:bug:` - Fix bug
  * ✨ `:sparkles:` - New feature
  * 📝 `:memo:` - Add documentation
  * 🚀 `:rocket:` - Deploy stuff
  * 💚 `:green_heart:` - Fix CI build
  * ✅ `:white_check_mark:` - Add tests
  * 🔒 `:lock:` - Fix security issue
  * ⬆️ `:arrow_up:` - Upgrade dependencies
  * ⬇️ `:arrow_down:` - Downgrade dependencies

### JavaScript/JSX Styleguide

* Use 2 spaces for indentation
* Use semicolons
* Use single quotes for strings
* Use `const` by default, `let` only when reassigning
* No `var`
* Use arrow functions `=>` instead of function expressions
* Use template literals for dynamic strings
* Max line length: 100 characters
* One blank line between functions

```javascript
// Good
const greet = (name) => {
  const message = `Hello, ${name}!`;
  console.log(message);
};

// Bad
var greet = function(name) {
  var message = "Hello, " + name + "!";
  console.log(message)
};
```

### CSS Styleguide

* Use 2 spaces for indentation
* Use kebab-case for class names
* Organize properties alphabetically
* Use CSS variables for colors and common values
* Avoid inline styles
* Keep colors in variables.css

```css
/* Good */
.button-primary {
  align-items: center;
  background-color: var(--primary-color);
  border-radius: 8px;
  cursor: pointer;
  display: flex;
  padding: 12px 24px;
}

/* Bad */
.buttonPrimary {
  padding: 12px 24px;
  background: #2563eb;
  border-radius: 8px;
}
```

### Python Styleguide

* Follow PEP 8
* Use 4 spaces for indentation
* Use snake_case for functions and variables
* Use UPPER_CASE for constants
* Write docstrings for all functions
* Maximum line length: 79 characters

```python
# Good
def fetch_user_data(user_id):
    """Fetch user data from database."""
    query = User.query.filter_by(id=user_id)
    return query.first()

# Bad
def fetch_user_data(user_id):
    return User.query.filter_by(id=user_id).first()
```

### React Component Styleguide

```javascript
// Use functional components
// Good
function UserCard({ user }) {
  return <div className="user-card">{user.name}</div>;
}

// Organize imports
import React, { useState } from 'react';
import { useSelector } from 'react-redux';
import UserService from '../../services/userService';
import '../../styles/components/user-card.css';

// Use destructuring
const { name, email, role } = user;

// Props naming
export default function Component({
  isPrimary = false,
  maxItems = 10,
  onClickHandler,
  items = []
}) {
  // component code
}
```

---

## Testing Guidelines

### Backend Tests

```javascript
describe('Auth Service', () => {
  describe('login', () => {
    it('should return user and token on successful login', async () => {
      // Arrange
      const email = 'user@example.com';
      const password = 'password123';

      // Act
      const result = await authService.login(email, password);

      // Assert
      expect(result).toHaveProperty('token');
      expect(result).toHaveProperty('user');
    });
  });
});
```

### Frontend Tests

```javascript
describe('UserCard Component', () => {
  it('should render user name', () => {
    const user = { name: 'John Doe', email: 'john@example.com' };
    render(<UserCard user={user} />);
    
    expect(screen.getByText('John Doe')).toBeInTheDocument();
  });
});
```

---

## Development Environment Setup

1. Fork and clone the repository
2. Install dependencies: `npm install`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Write/update tests
6. Run tests: `npm test`
7. Lint code: `npm run lint`
8. Commit with conventional message
9. Push and create pull request

---

## Project Structure

```
mentorpath/
├── backend/          # Node.js/Express backend
├── frontend/         # React frontend
├── scraper/          # Python scraper
├── search-engine/    # OpenSearch
└── docs/            # Documentation
```

---

## Additional Notes

### Issue and Pull Request Labels

* `bug` - Something isn't working
* `enhancement` - New feature or request
* `documentation` - Improvements or additions to documentation
* `good first issue` - Good for newcomers
* `help wanted` - Extra attention is needed
* `question` - Further information is requested
* `wontfix` - This will not be worked on

---

## Questions?

Don't hesitate to ask! You can:
* Open an issue with your question
* Email: support@mentorpath.com
* Check existing documentation first

---

## Before You Contribute

### Prerequisites Knowledge

* JavaScript/JavaScript basics
* React concepts (hooks, components, state)
* Express.js basics
* MongoDB queries
* Git workflow

### Recommended Tools

* VSCode
* Node.js 16+
* MongoDB
* Postman or Thunder Client
* Git

---

## Recognition

Contributors will be:
1. Added to CONTRIBUTORS.md
2. Acknowledged in release notes
3. Credited on the website

---

## Additional Resources

* [Development Guidelines](./DEVELOPMENT_GUIDELINES.md)
* [API Documentation](./API_DOCUMENTATION.md)
* [Setup Guide](./SETUP.txt)
* [Project Structure](./PROJECT_STRUCTURE.txt)

---

Thank you for contributing to MentorPath! 🎉
