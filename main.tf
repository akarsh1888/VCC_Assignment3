provider "google" {
  credentials = file("/home/akarsh-vm/gcp-key.json") 
  project     = "vcc-cloud-task-491711"             
  region      = "us-central1"
  zone        = "us-central1-a"
}

resource "google_compute_instance" "burst_instance" {
  name         = "cloud-burst-node"
  machine_type = "e2-micro" # Small, free-tier eligible instance

  boot_disk {
    initialize_params {
      image = "debian-cloud/debian-11"
    }
  }

  network_interface {
    network = "default"
    access_config {
    }
  }

  metadata_startup_script = <<-EOT
    #!/bin/bash
    apt-get update
    apt-get install -y python3-pip python3-flask
    
    cat <<EOF > /home/app.py
from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "Hello! I am the GCP Cloud Instance. I am handling the overflow traffic!"
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
EOF
    nohup python3 /home/app.py &
  EOT

  tags = ["http-server"]
}

resource "google_compute_firewall" "default" {
  name    = "burst-firewall"
  network = "default"

  allow {
    protocol = "tcp"
    ports    = ["80"]
  }

  source_ranges = ["0.0.0.0/0"]
  target_tags   = ["http-server"]
}

output "gcp_instance_public_ip" {
  value = google_compute_instance.burst_instance.network_interface.0.access_config.0.nat_ip
}