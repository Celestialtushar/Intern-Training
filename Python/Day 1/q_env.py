def load_env(file_path):
    env_vars = {}

    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()

            # Skip empty lines and comments
            if not line or line.startswith("#"):
                continue

            # Split key and value
            key, value = line.split("=", 1)

            env_vars[key.strip()] = value.strip()

    return env_vars


# Example usage
env = load_env(".env")
print(env)