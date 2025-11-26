"""
Setup helper for guiding users through NiFi MCP Server configuration.

This module provides interactive setup guidance and validation for environment variables.
"""

from typing import Dict, List, Optional, Tuple
import os


class SetupGuide:
    """Interactive setup guide for NiFi MCP Server configuration."""
    
    @staticmethod
    def get_required_config() -> Dict[str, Dict[str, str]]:
        """Get required configuration with descriptions and examples."""
        return {
            "connection": {
                "OPENFLOW_BASE_URL": {
                    "description": "Snowflake Openflow base URL (required)",
                    "example": "https://of--sfengineering-openflow-dev-preprod8.awsuswest2preprod8.pp-snowflakecomputing.app/ncover-pp8",
                    "required": True
                }
            },
            "authentication": {
                "OPENFLOW_PAT": {
                    "description": "Snowflake Programmatic Access Token (PAT) for authentication",
                    "example": "sfp-...(your PAT token)",
                    "required": True,
                    "sensitive": True
                }
            },
            "security": {
                "VERIFY_SSL": {
                    "description": "Verify SSL certificates (true/false)",
                    "example": "true",
                    "default": "true",
                    "required": False
                },
                "CA_BUNDLE": {
                    "description": "Path to custom CA certificate bundle",
                    "example": "/path/to/ca-bundle.crt",
                    "required": False
                }
            },
            "permissions": {
                "NIFI_READONLY": {
                    "description": "Read-only mode (true for safe exploration, false for modifications)",
                    "example": "false",
                    "default": "true",
                    "required": False
                }
            }
        }
    
    @staticmethod
    def validate_current_config() -> Tuple[bool, List[str], List[str]]:
        """
        Validate current environment configuration.
        
        Returns:
            Tuple of (is_valid, errors, warnings)
        """
        errors = []
        warnings = []
        
        # Check required: OPENFLOW_BASE_URL
        openflow_base_url = os.getenv("OPENFLOW_BASE_URL")
        if not openflow_base_url:
            errors.append("❌ OPENFLOW_BASE_URL is required but not set")
            errors.append("   Example: export OPENFLOW_BASE_URL='https://of--yourinstance.snowflakecomputing.app/your-prefix'")
        elif not openflow_base_url.startswith("http"):
            errors.append("❌ OPENFLOW_BASE_URL must start with 'http://' or 'https://'")
        
        # Check required: OPENFLOW_PAT
        openflow_pat = os.getenv("OPENFLOW_PAT")
        if not openflow_pat:
            errors.append("❌ OPENFLOW_PAT (Programmatic Access Token) is required but not set")
            errors.append("   Example: export OPENFLOW_PAT='sfp-...'")
            errors.append("   See: https://docs.snowflake.com/en/user-guide/programmatic-access-tokens")
        
        # Check SSL verification
        verify_ssl = os.getenv("VERIFY_SSL", "true").lower()
        if verify_ssl == "false":
            warnings.append("⚠️  SSL verification disabled (VERIFY_SSL=false)")
            warnings.append("   This is insecure for production use")
        
        # Check readonly mode
        readonly = os.getenv("NIFI_READONLY", "true").lower()
        if readonly == "false":
            warnings.append("⚠️  Write operations enabled (NIFI_READONLY=false)")
            warnings.append("   Be careful - you can modify flows!")
        
        is_valid = len(errors) == 0
        return is_valid, errors, warnings
    
    @staticmethod
    def get_setup_instructions() -> str:
        """Get comprehensive setup instructions."""
        return """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║           NiFi MCP Server - Snowflake Openflow Setup Guide                  ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

📋 REQUIRED CONFIGURATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Snowflake Openflow Base URL (REQUIRED)
   
   Your Openflow URL will look like:
   https://of--<account>-<suffix>.snowflakecomputing.app/<your-prefix>
   
   Example:
   export OPENFLOW_BASE_URL="https://of--sfengineering-openflow-dev-preprod8.awsuswest2preprod8.pp-snowflakecomputing.app/ncover-pp8"

2. Programmatic Access Token (REQUIRED)
   
   Generate a PAT token in Snowflake and use it for authentication:
   export OPENFLOW_PAT="sfp-..."
   
   📖 PAT Documentation:
   https://docs.snowflake.com/en/user-guide/programmatic-access-tokens

3. Permissions (Optional)
   
   For read-only mode (safe exploration):
   export NIFI_READONLY="true"  # Default
   
   For write operations (flow building):
   export NIFI_READONLY="false"

🔒 SECURITY OPTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SSL Verification (production):
export VERIFY_SSL="true"  # Default

SSL Verification (dev/test with self-signed certs):
export VERIFY_SSL="false"

Custom CA Bundle:
export CA_BUNDLE="/path/to/ca-bundle.crt"

⚡ QUICK START FOR SNOWFLAKE OPENFLOW
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# 1. Set your Openflow base URL
export OPENFLOW_BASE_URL="https://of--sfengineering-openflow-dev-preprod8.awsuswest2preprod8.pp-snowflakecomputing.app/ncover-pp8"

# 2. Set your Programmatic Access Token
export OPENFLOW_PAT="sfp-your-token-here"

# 3. Enable write operations (for building flows)
export NIFI_READONLY="false"

# 4. Verify configuration
python -c "from nifi_mcp_server.setup_helper import SetupGuide; SetupGuide.check_and_report()"

📝 GENERATING A PROGRAMMATIC ACCESS TOKEN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

In Snowflake, run the following SQL to create a PAT:

  ALTER USER <username> ADD PROGRAMMATIC ACCESS TOKEN <token_name>;

This will return a token starting with "sfp-". Store this securely and use it
as your OPENFLOW_PAT environment variable.

For more details:
https://docs.snowflake.com/en/user-guide/programmatic-access-tokens

✅ VERIFICATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Run this command to verify your configuration:
python -c "from nifi_mcp_server.setup_helper import SetupGuide; SetupGuide.check_and_report()"

"""
    
    @staticmethod
    def check_and_report() -> bool:
        """
        Check configuration and print detailed report.
        
        Returns:
            True if configuration is valid, False otherwise
        """
        print("\n🔍 Checking NiFi MCP Server Configuration...\n")
        
        is_valid, errors, warnings = SetupGuide.validate_current_config()
        
        if errors:
            print("❌ CONFIGURATION ERRORS:\n")
            for error in errors:
                print(f"  {error}")
            print()
        
        if warnings:
            print("⚠️  CONFIGURATION WARNINGS:\n")
            for warning in warnings:
                print(f"  {warning}")
            print()
        
        if is_valid and not warnings:
            print("✅ Configuration is valid!\n")
            print("📝 Current configuration:")
            print(f"   OPENFLOW_BASE_URL: {os.getenv('OPENFLOW_BASE_URL')}")
            print(f"   NIFI_READONLY: {os.getenv('NIFI_READONLY', 'true')}")
            
            if os.getenv("OPENFLOW_PAT"):
                print(f"   Authentication: Programmatic Access Token (configured)")
            else:
                print(f"   Authentication: None")
            print()
        elif is_valid:
            print("✅ Configuration is valid (with warnings)\n")
        else:
            print("❌ Configuration is INVALID\n")
            print("📖 For setup instructions, run:")
            print("   python -c \"from nifi_mcp_server.setup_helper import SetupGuide; print(SetupGuide.get_setup_instructions())\"")
            print()
        
        return is_valid
    
    @staticmethod
    def get_missing_config_message() -> str:
        """Get user-friendly message for missing configuration."""
        return """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                  ⚠️  NiFi MCP Server Not Configured                          ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

The NiFi MCP Server requires configuration before use.

📋 MINIMUM REQUIRED:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Set your Snowflake Openflow base URL:
   export OPENFLOW_BASE_URL="https://of--yourinstance.snowflakecomputing.app/your-prefix"

2. Set your Programmatic Access Token:
   export OPENFLOW_PAT="sfp-your-token-here"

3. Enable write operations (if you want to build flows):
   export NIFI_READONLY="false"

💡 QUICK EXAMPLE FOR SNOWFLAKE OPENFLOW:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

export OPENFLOW_BASE_URL="https://of--sfengineering-openflow-dev-preprod8.awsuswest2preprod8.pp-snowflakecomputing.app/ncover-pp8"
export OPENFLOW_PAT="sfp-..."
export NIFI_READONLY="false"

📖 For detailed setup instructions:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Run: python -c "from nifi_mcp_server.setup_helper import SetupGuide; print(SetupGuide.get_setup_instructions())"

Or check the README.md file in the project root.

Generate a PAT in Snowflake:
https://docs.snowflake.com/en/user-guide/programmatic-access-tokens

"""


def validate_config_or_exit():
    """Validate configuration and exit with helpful message if invalid."""
    is_valid, errors, warnings = SetupGuide.validate_current_config()
    
    if not is_valid:
        print(SetupGuide.get_missing_config_message())
        import sys
        sys.exit(1)
    
    if warnings:
        print("⚠️  Configuration warnings detected:")
        for warning in warnings:
            print(f"  {warning}")
        print()


def get_jdbc_driver_troubleshooting() -> str:
    """Get troubleshooting guide for JDBC driver issues."""
    return """
╔══════════════════════════════════════════════════════════════════════════════╗
║           JDBC Driver Requirement for Database Connections                  ║
╚══════════════════════════════════════════════════════════════════════════════╝

Common Error:
  "Driver class com.mysql.cj.jdbc.Driver is not found"
  "ClassNotFoundException: [database].jdbc.Driver"

Root Cause:
  NiFi does not include JDBC drivers by default. They must be installed by your
  NiFi administrator on the NiFi server(s).

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  IMPORTANT: This MCP server cannot install JDBC drivers remotely.

JDBC drivers must be installed on the NiFi server by an administrator with
server access. This typically involves:

1. Downloading the appropriate JDBC driver JAR file
2. Copying it to NiFi's lib directory
3. Restarting NiFi

Contact your NiFi administrator to:
  - Install the required JDBC driver for your database
  - Confirm which databases are already supported
  - Get the correct driver class name to use

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

COMMON JDBC DRIVERS NEEDED:

  MySQL/MariaDB:
    Driver Class: com.mysql.cj.jdbc.Driver
    JAR: mysql-connector-j-8.3.0.jar
  
  PostgreSQL:
    Driver Class: org.postgresql.Driver
    JAR: postgresql-42.x.x.jar
  
  Oracle:
    Driver Class: oracle.jdbc.OracleDriver
    JAR: ojdbc8.jar (or ojdbc11.jar)
  
  SQL Server:
    Driver Class: com.microsoft.sqlserver.jdbc.SQLServerDriver
    JAR: mssql-jdbc-12.x.x.jar

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ALTERNATIVE: Use CDC Processors (No JDBC Driver Needed!)

For real-time data capture, consider using NiFi's CDC processors which don't
require JDBC drivers:

  - MySQL: CaptureChangeMySQL (uses binlog protocol)
  - MongoDB: CaptureChangeMongoDB
  - SQL Server: Use Debezium connectors

These are often more efficient than JDBC-based approaches.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Once drivers are installed by your administrator, you can use this MCP server to:
  ✅ Create and configure DBCPConnectionPool controller services
  ✅ Build complete database integration flows
  ✅ Manage all NiFi operations remotely
"""

