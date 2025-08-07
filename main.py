import boto3

BUCKET_NAME = 'my-bucket-python-2025'

s3 = boto3.client('s3')

def upload_file(local, remote):
    try:
        s3.upload_file(local, BUCKET_NAME, remote)
        print(f'File "{local}" uploaded as "{remote}"')
    except Exception as e:
        print(f'Error uploading file: {e}')

def download_file(remote, local):
    try:
        s3.download_file(BUCKET_NAME, remote, local)
        print(f'File "{remote}" downloaded as "{local}"')
    except Exception as e:
        print(f'Error downloading file: {e}')

def list_files():
    try:
        objects = s3.list_objects_v2(Bucket=BUCKET_NAME)
        print('Files in the bucket:')
        for obj in objects.get('Contents', []):
            print(f" - {obj['Key']}")
    except Exception as e:
        print(f'Error listing files: {e}')

def menu():
    while True:
        print("\n--- AWS S3 File Manager ---")
        print("1. Upload file")
        print("2. Download file")
        print("3. List files")
        print("4. Exit")
        option = input("Choose an option: ")

        if option == '1':
            local = input("Local file name: ")
            remote = input("Name to use in S3: ")
            upload_file(local, remote)
        elif option == '2':
            remote = input("S3 file name: ")
            local = input("Name to save locally: ")
            download_file(remote, local)
        elif option == '3':
            list_files()
        elif option == '4':
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    menu()
