import json
import os


def capture(session, out_dir: str, region: str = "us-east-1") -> str:
    ec2 = session.client("ec2")
    dest = os.path.join(out_dir, "aws_configs", region)
    base_real = os.path.realpath(out_dir)
    dest_real = os.path.realpath(dest)
    if os.path.commonpath([base_real, dest_real]) != base_real:
        raise Exception("Invalid file path")
    os.makedirs(dest_real, exist_ok=True)
    writes = {
        "SecurityGroups.json": {"SecurityGroups": ec2.describe_security_groups()["SecurityGroups"]},
        "Reservations.json": {"Reservations": ec2.describe_instances()["Reservations"]},
        "NetworkInterfaces.json": {"NetworkInterfaces": ec2.describe_network_interfaces()["NetworkInterfaces"]},
    }
    for name, payload in writes.items():
        file_path = os.path.join(dest_real, name)
        file_real = os.path.realpath(file_path)
        if os.path.commonpath([base_real, file_real]) != base_real:
            raise Exception("Invalid file path")
        with open(file_real, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
    return out_dir
