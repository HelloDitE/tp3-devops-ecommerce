output "region" {
  value = var.aws_region
}

output "api_port" {
  value = var.api_port
}

output "security_group" {
  value = aws_security_group.api_sg.name
}

output "key_name" {
  value = aws_key_pair.api_key.key_name
}

output "api_public_ip" {
  description = "IP publique EC2 API"
  value       = aws_instance.api.public_ip
}
