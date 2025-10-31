#!/usr/bin/env python3
"""
OpenAPI Specification Validator

This script validates an OpenAPI YAML specification file against the OpenAPI 3.1 schema.
It uses the openapi-spec-validator library to perform comprehensive validation.

Usage:
    python validate_openapi.py <path_to_yaml_file>

Example:
    python validate_openapi.py bank-api.yaml

Requirements:
    - openapi-spec-validator
    - pyyaml

Install with:
    pip install openapi-spec-validator pyyaml
"""

import sys
import yaml
from pathlib import Path
from typing import Dict, Any
from openapi_spec_validator import validate
from openapi_spec_validator.readers import read_from_filename
from openapi_spec_validator.validation.exceptions import OpenAPIValidationError


def load_yaml_file(file_path: str) -> Dict[str, Any]:
    """
    Load a YAML file and return its contents as a dictionary.

    Args:
        file_path: Path to the YAML file

    Returns:
        Dictionary containing the YAML contents

    Raises:
        FileNotFoundError: If the file doesn't exist
        yaml.YAMLError: If the file is not valid YAML
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(path, 'r', encoding='utf-8') as f:
        try:
            return yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise yaml.YAMLError(f"Invalid YAML format: {e}")


def validate_openapi_spec(file_path: str) -> bool:
    """
    Validate an OpenAPI specification file against the OpenAPI 3.1 schema.

    Args:
        file_path: Path to the OpenAPI YAML file

    Returns:
        True if validation succeeds, False otherwise
    """
    print(f"Validating OpenAPI specification: {file_path}")
    print("-" * 80)

    try:
        # Load the YAML file
        print("Loading YAML file...")
        spec_dict = load_yaml_file(file_path)

        # Display basic info
        info = spec_dict.get('info', {})
        print(f"API Title: {info.get('title', 'N/A')}")
        print(f"API Version: {info.get('version', 'N/A')}")
        print(f"OpenAPI Version: {spec_dict.get('openapi', 'N/A')}")
        print("-" * 80)

        # Validate against OpenAPI schema
        print("Validating against OpenAPI 3.1 schema...")

        # Validate the specification directly
        validate(spec_dict)

        print("✓ Validation successful!")
        print("-" * 80)

        # Display summary statistics
        paths = spec_dict.get('paths', {})
        schemas = spec_dict.get('components', {}).get('schemas', {})

        print("Specification Summary:")
        print(f"  Total endpoints: {len(paths)}")
        print(f"  Total schemas: {len(schemas)}")

        # Count operations
        operations = []
        for path, methods in paths.items():
            for method in ['get', 'post', 'put', 'patch', 'delete', 'options', 'head']:
                if method in methods:
                    operations.append(f"{method.upper()} {path}")

        print(f"  Total operations: {len(operations)}")
        print()
        print("Operations:")
        for op in operations:
            print(f"    {op}")

        print("-" * 80)
        print("✓ OpenAPI specification is valid!")

        return True

    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        return False

    except yaml.YAMLError as e:
        print(f"✗ YAML Error: {e}")
        return False

    except OpenAPIValidationError as e:
        print("✗ OpenAPI Validation Error:")
        print(f"  {e}")

        # Try to provide more detailed error information
        if hasattr(e, 'schema_path'):
            print(f"  Schema path: {e.schema_path}")
        if hasattr(e, 'message'):
            print(f"  Message: {e.message}")

        return False

    except Exception as e:
        print(f"✗ Unexpected error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main entry point for the validation script."""

    # Check if file path is provided
    if len(sys.argv) < 2:
        print("Usage: python validate_openapi.py <path_to_yaml_file>")
        print()
        print("Example:")
        print("  python validate_openapi.py bank-api.yaml")
        sys.exit(1)

    file_path = sys.argv[1]

    # Validate the specification
    is_valid = validate_openapi_spec(file_path)

    # Exit with appropriate code
    sys.exit(0 if is_valid else 1)


if __name__ == "__main__":
    main()
