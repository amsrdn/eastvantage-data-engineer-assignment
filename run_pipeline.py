import subprocess

print("Step 1: Setting up database...")
subprocess.run(["python", "scripts/setup_database.py"])

print("Step 2: Running SQL solution...")
subprocess.run(["python", "scripts/sql_solution.py"])

print("Step 3: Running Pandas solution...")
subprocess.run(["python", "scripts/pandas_solution.py"])

print("Pipeline completed successfully.")