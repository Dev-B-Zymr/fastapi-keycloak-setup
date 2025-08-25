from fastapi import HTTPException, status
from keycloak.exceptions import KeycloakAuthenticationError
from src.config import keycloak_openid
from src.models import UserInfo


class AuthService:
    @staticmethod
    def authenticate_user(username: str, password: str) -> str:
        """
        Authenticate the user using Keycloak and return an access token.
        """
        try:
            token = keycloak_openid.token(username, password)
            return token["access_token"]
        except KeycloakAuthenticationError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password",
            )

    @staticmethod
    def verify_token(token: str) -> UserInfo:
        """
        Verify the given token and return user information including roles.
        """
        try:
            # First, verify the token using the introspect method
            token_info = keycloak_openid.introspect(token)
            
            if not token_info.get('active', False):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED, 
                    detail="Invalid or expired token"
                )
                
            # Get user info
            user_info = keycloak_openid.userinfo(token)
            if not user_info:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED, 
                    detail="Could not retrieve user info"
                )
            
            # Get roles from the token info
            realm_access = token_info.get('realm_access', {})
            resource_access = token_info.get('resource_access', {})
            
            # Combine all roles (realm and client roles)
            roles = []
            if 'roles' in realm_access:
                roles.extend(realm_access['roles'])
            
            # Add client roles if any
            client_id = keycloak_openid.client_id
            if client_id in resource_access and 'roles' in resource_access[client_id]:
                roles.extend(resource_access[client_id]['roles'])
            
            return UserInfo(
                preferred_username=user_info.get("preferred_username"),
                email=user_info.get("email"),
                full_name=user_info.get("name"),
                roles=roles
            )
            
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Could not validate credentials: {str(e)}",
            )
