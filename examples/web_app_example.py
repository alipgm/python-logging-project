"""
Example of using logging in a web application context
"""

import logging
from src.assignments.dict_config import configure_logging_with_dict

# Configure logging
configure_logging_with_dict()
logger = logging.getLogger(__name__)

class WebApp:
    """Simulated web application with logging"""
    
    def __init__(self):
        logger.info("Web application initialized")
    
    def handle_request(self, request_path, user_id):
        """Handle web request with logging"""
        logger.info(f"Handling request: {request_path} from user: {user_id}")
        
        try:
            if request_path == "/api/data":
                return self.get_data()
            elif request_path == "/api/users":
                return self.get_users()
            else:
                logger.warning(f"Unknown request path: {request_path}")
                return {"error": "Not found"}
                
        except Exception as e:
            logger.error(f"Error handling request {request_path}: {e}", exc_info=True)
            return {"error": "Internal server error"}
    
    def get_data(self):
        """Get data with logging"""
        logger.debug("Retrieving data from database")
        # Simulate database operation
        return {"data": [1, 2, 3, 4, 5]}
    
    def get_users(self):
        """Get users with logging"""
        logger.debug("Retrieving users from database")
        # Simulate database operation
        return {"users": ["user1", "user2", "user3"]}

# Example usage
if __name__ == "__main__":
    app = WebApp()
    app.handle_request("/api/data", "user123")
    app.handle_request("/api/unknown", "user456")