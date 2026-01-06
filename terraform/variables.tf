variable "aws_region" {
  description = "Région AWS free tier"
  type        = string
  default     = "eu-west-3"
}

variable "api_port" {
  description = "Port ouvert pour l'API"
  type        = number
  default     = 5000
}

variable "instance_type" {
  description = "Free tier constraint"
  type        = string
  default     = "t3.micro"
}