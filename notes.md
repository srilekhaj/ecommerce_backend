npm create vite@latest frontend -- --template react
cd frontend
npm install



docker compose down

docker compose up --build

cd ecommerce_backend
docker compose -f docker/docker-compose.yml up --build