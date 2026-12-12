student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter how many backups you want to make: "))
 
total_mb = file_count * average_size_mb #calculates total size of all the files
total_gb = total_mb / 1024 #calculates file size in Gigabytes
total_megabits = total_mb * 8 
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

#Storage required by all backups
backup_storage_mb = number_of_backup_copies * total_mb
backup_storage_gb = backup_storage_mb / 1024
 
print("Student:", student_name)
print(f"Total storage: {total_mb:.2f} MB")
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print(f"Storage with one backup copy: {total_mb * 2:.2f} MB")
print("Total storage required by backups (MB):", backup_storage_mb)
print("Approx. total storage required by backups (GB):", backup_storage_gb)

