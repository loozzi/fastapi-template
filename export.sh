#!/bin/bash

# Script to export all variables from a .env file
# Usage: source export_env.sh [path_to_env_file]
# or: ./export_env.sh [path_to_env_file]

# Default .env file path
ENV_FILE="${1:-.env}"

# Check if .env file exists
if [[ ! -f "$ENV_FILE" ]]; then
    echo "Error: .env file not found at: $ENV_FILE" >&2
    exit 1
fi

echo "Loading environment variables from: $ENV_FILE"

# Read the .env file and export variables
while IFS= read -r line || [[ -n "$line" ]]; do
    # Skip empty lines and comments
    if [[ -z "$line" || "$line" =~ ^[[:space:]]*# ]]; then
        continue
    fi
    
    # Skip lines that don't contain '='
    if [[ ! "$line" =~ = ]]; then
        continue
    fi
    
    # Extract variable name and value
    # Handle quotes and spaces properly
    if [[ "$line" =~ ^[[:space:]]*([A-Za-z_][A-Za-z0-9_]*)[[:space:]]*=[[:space:]]*(.*)[[:space:]]*$ ]]; then
        var_name="${BASH_REMATCH[1]}"
        var_value="${BASH_REMATCH[2]}"
        
        # Remove surrounding quotes if present
        if [[ "$var_value" =~ ^\"(.*)\"$ ]] || [[ "$var_value" =~ ^\'(.*)\'$ ]]; then
            var_value="${BASH_REMATCH[1]}"
        fi
        
        # Export the variable
        export "$var_name"="$var_value"
        echo "Exported: $var_name"
    else
        echo "Warning: Skipping malformed line: $line" >&2
    fi
done < "$ENV_FILE"

echo "Environment variables exported successfully!"

# Optional: Show all exported variables from the .env file
if [[ "${2}" == "--show" || "${2}" == "-s" ]]; then
    echo ""
    echo "Current exported variables:"
    while IFS= read -r line || [[ -n "$line" ]]; do
        if [[ -z "$line" || "$line" =~ ^[[:space:]]*# || ! "$line" =~ = ]]; then
            continue
        fi
        
        if [[ "$line" =~ ^[[:space:]]*([A-Za-z_][A-Za-z0-9_]*)[[:space:]]*= ]]; then
            var_name="${BASH_REMATCH[1]}"
            echo "$var_name=${!var_name}"
        fi
    done < "$ENV_FILE"
fi