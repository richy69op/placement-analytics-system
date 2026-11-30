# Use a lightweight official Python image as our starting point
FROM python:3.11-slim

# Create a folder inside the container to hold our project, and move into it
WORKDIR /app

# Copy ONLY the dependency list first (not the whole project yet).
# Docker caches each instruction as a "layer" — as long as requirements.txt
# doesn't change, Docker reuses the cached install step on future rebuilds
# instead of reinstalling everything from scratch. Big time-saver.
COPY requirements.txt .

# Install all Python dependencies inside the container
RUN pip install --no-cache-dir -r requirements.txt

# Now copy everything else — app.py, train_model.py, your saved .pkl model
# files, the .streamlit/ config folder, etc.
COPY . .

# Tell Docker this container listens on port 8501 (Streamlit's default)
EXPOSE 8501

# The command that runs when the container starts.
# --server.address=0.0.0.0 is required — without it, Streamlit only listens
# for connections from inside the container itself, and you won't be able
# to reach it from your browser on the host machine.
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
