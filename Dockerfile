FROM apache/airflow:2.7.1

# Copy the requirements file into the container
COPY requirements.txt .

# Install the libraries
RUN pip install --no-cache-dir -r requirements.txt