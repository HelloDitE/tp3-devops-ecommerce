provider "aws" {
  region = var.aws_region
}

provider "local" {
}

# Génération future de clé SSH
resource "aws_key_pair" "api_key" {
  key_name   = "tp3-api-key"
  public_key = file("${path.module}/keys/id_rsa.pub")
}

resource "aws_security_group" "api_sg" {
  name = "tp3-api-sg"

  # Règle pour SSH (Ansible en a besoin !)
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Règle pour l'API Flask
  ingress {
    from_port   = var.api_port
    to_port     = var.api_port
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Recherche de l'AMI Amazon Linux gratuite
data "aws_ami" "linux" {
  most_recent = true

  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }

  owners = ["amazon"]
}

# Instance EC2 pour l’API Python
resource "aws_instance" "api" {
  ami           = data.aws_ami.linux.id
  instance_type = var.instance_type
  key_name      = aws_key_pair.api_key.key_name

  vpc_security_group_ids = [aws_security_group.api_sg.id]

  tags = {
    Name = "tp3-api"
  }
}
