import os

def upload_file_to_s3(file, filename):

    # Create local folder if not exists
    upload_dir = "local_s3"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, filename)

    with open(file_path, "wb") as f:
        for chunk in file.chunks():
            f.write(chunk)

    return f"local-s3://{filename}"