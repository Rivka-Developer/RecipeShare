# RecipeShare

This project is a web-based application designed for managing and sharing recipes. It provides a comprehensive interface for users to browse, create, and manage culinary content through a responsive and modern frontend.

## Project Overview

RecipeShare consists of a frontend built with Angular 19 and a backend developed in Python[cite: 1]. The system supports different user roles, including standard users, uploaders, and administrators, allowing for organized content management and moderation[cite: 1].

## Features

*   Recipe Management: Full CRUD functionality for recipes, including image management and version control[cite: 1].
*   User Authentication: Secure login and registration system for managing user sessions[cite: 1].
*   Search and Discovery: Integrated search and gallery components for easy recipe navigation[cite: 1].
*   Admin Panel: Dedicated administrative tools for system management[cite: 1].
*   Responsive Design: Built using Bootstrap 5.3 to ensure seamless usage across mobile and desktop devices[cite: 1].

## Tech Stack

*   Frontend Framework: Angular 19[cite: 1]
*   Styling: CSS3 and Bootstrap 5.3[cite: 1]
*   Icons: Bootstrap Icons[cite: 1]
*   Backend: Python[cite: 1]
*   Programming Language: TypeScript[cite: 1]
*   Testing: Karma and Jasmine[cite: 1]

## Prerequisites

*   Node.js: Recommended version 18.19.1, 20.11.1, or higher[cite: 1]
*   npm (Node Package Manager)[cite: 1]
*   Python environment for the backend services[cite: 1]

## Installation and Setup

1.  Clone the repository to your local machine.
2.  Navigate to the `frontend` directory:
    ```bash
    cd frontend
    ```
3.  Install dependencies:
    ```bash
    npm install
    ```

## Running the Application

### Frontend Development Server
To run the Angular application locally:
ng serve
The application will be available at http://localhost:4200/.

### Production Build
To generate production-ready files:
ng build
The output will be located in the dist/recipe-frontend directory.
