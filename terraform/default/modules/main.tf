# this is the main deployment modules
# this should marshall all dependent module (plus any extra bits of glue)
# propogate the basic deploy name, environment, version, unique_name details 
# and add in any specific config needed for child modules

module "lambda" {
  source      = "git@github.com:ucl-isd/easikit-terraform-lambda.git//module?ref=v2"

  secrets_permissions   = local.secrets_map

  # the propogated from the terraform.tfvars.json config element, all mandatory
  func_name             = local.config.func_name         # (from target tfvars)
  func_version          = local.config.func_version      # (defined in the target tfvars)


  # the propogated from the terraform.tfvars.json config element, can be omitted
  private_connection    = local.config.private      # (primarily module tfvars)
  env_vars              = local.env_vars            # (combination of module and target)

  # core variables, from variables.tf, always just here
  name        = var.name
  serv        = var.serv
  env         = var.env
  vrsn        = var.vrsn
}

locals {
  # will auto update as things are added to config vars
  # under { "config": "endpoints": { ... } }
  # will associate them with the above lambda
  # to include a second lambda, create additional lambda_maps and merge() them
  lambda_map = { for e, ep in local.config.endpoints: e => {
      lambda_name       = module.lambda.lambda_function_name
      lambda_invoke_arn = module.lambda.lambda_function_invoke_arn
      http_method       = ep.http_method
      resource_path     = ep.resource_path
    }
  }

  secrets_map = {
    secret = {
      secrets_id   = module.secrets.secrets_id
      secrets_arn  = module.secrets.secrets_arn  
      secrets_name  = module.secrets.secrets_name
    }
  }
}


module "gateway" {
  source      = "git@github.com:ucl-isd/easikit-terraform-api-gateway.git//module?ref=v2"

  # output variables from the lambda modules
  lambda_functions      = local.lambda_map                   # (required)

  # the propogated from the terraform.tfvars.json config element
  domain_name           = local.config.publish.domain_name   # (from target tfvars)
  context_path          = local.config.publish.context_path  # (from module tfvars)
  api_version           = local.config.publish.api_version   # (from target tfvars)
  authoriser            = local.config.publish.authoriser    # (from target tfvars)
  client_id             = local.config.publish.client_id     # (from target tfvars)
  heartbeat             = local.config.heartbeat             # (from target tfvars)

  # core variables, from variables.tf, always just here
  name        = var.name
  serv        = var.serv
  env         = var.env
  vrsn        = var.vrsn
}

module "secrets" {
  source = "git@github.com:ucl-isd/easikit-terraform-secrets.git//module"

  # the actual secrets, generally defined in the secrets.tf file
  secrets                 = local.secrets       # (required)

  # core variables, from variables.tf
  name                    = var.name
  env                     = var.env
  vrsn                    = var.vrsn
  serv                    = var.serv
}