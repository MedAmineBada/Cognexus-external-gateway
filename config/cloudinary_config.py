import cloudinary

from config import env

def init_cloudinary():
    """Configures Cloudinary with environment credentials."""
    cloudinary.config(
        cloud_name=env.CLOUDINARY_CLOUD_NAME,
        api_key=env.CLOUDINARY_API_KEY,
        api_secret=env.CLOUDINARY_API_SECRET,
        secure=True
    )