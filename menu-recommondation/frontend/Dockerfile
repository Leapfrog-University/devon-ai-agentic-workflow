FROM node:20-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the frontend code
COPY . .

# Expose Vite's default development port
EXPOSE 5173

# Start the Vite development server and expose on 0.0.0.0
CMD ["npm", "run", "dev", "--", "--host"]
