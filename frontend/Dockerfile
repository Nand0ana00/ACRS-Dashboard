FROM node:18-alpine
WORKDIR /app
# Use RUN echo to create the package.json file with the start script
RUN echo '{ "name": "your-frontend-project", "version": "0.1.0", "private": true, "dependencies": { "react": "^18.2.0", "react-dom": "^18.2.0", "react-scripts": "5.0.1" }, "scripts": { "start": "react-scripts start", "build": "react-scripts build", "test": "react-scripts test", "eject": "react-scripts eject" } }' > package.json
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
