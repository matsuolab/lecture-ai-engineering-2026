# ------------------------------------------------------------
# Upload frontend files.
#   Run npm run build in frontend/ first to create frontend/build.
# ------------------------------------------------------------
locals {
  frontend_build_dir = "${path.module}/../frontend/build"
  index_html_path    = "${local.frontend_build_dir}/index.html"

  # List all build files except index.html and config.js, which are handled separately.
  frontend_files = setsubtract(fileset(local.frontend_build_dir, "**"), ["index.html", "config.js"])

  # Set Content-Type from the file extension.
  content_types = {
    html  = "text/html"
    js    = "application/javascript"
    css   = "text/css"
    json  = "application/json"
    map   = "application/json"
    txt   = "text/plain"
    ico   = "image/x-icon"
    png   = "image/png"
    jpg   = "image/jpeg"
    jpeg  = "image/jpeg"
    gif   = "image/gif"
    svg   = "image/svg+xml"
    webp  = "image/webp"
    woff  = "font/woff"
    woff2 = "font/woff2"
  }
}

# Cache built JS and CSS normally because their filenames include hashes.
resource "aws_s3_object" "frontend" {
  for_each = local.frontend_files

  bucket       = aws_s3_bucket.website.id
  key          = each.value
  source       = "${local.frontend_build_dir}/${each.value}"
  etag         = filemd5("${local.frontend_build_dir}/${each.value}")
  content_type = lookup(local.content_types, lower(element(split(".", each.value), length(split(".", each.value)) - 1)), "application/octet-stream")
}

# Insert a script tag to load config.js before uploading index.html.
resource "aws_s3_object" "index_html" {
  bucket        = aws_s3_bucket.website.id
  key           = "index.html"
  content_type  = "text/html"
  cache_control = "no-cache" # Serve the updated page immediately after redeployment.

  content = fileexists(local.index_html_path) ? replace(
    file(local.index_html_path),
    "</head>",
    "<script src=\"/config.js\"></script></head>",
  ) : ""

  lifecycle {
    precondition {
      condition     = fileexists(local.index_html_path)
      error_message = "Missing frontend/build/index.html. Build the frontend before running Terraform."
    }
  }
}

# config.js passes the API URL and Cognito IDs to the frontend.
resource "aws_s3_object" "config_js" {
  bucket        = aws_s3_bucket.website.id
  key           = "config.js"
  content_type  = "application/javascript"
  cache_control = "no-cache"

  content = templatefile("${path.module}/templates/config.js.tftpl", {
    api_endpoint        = local.chat_api_endpoint
    user_pool_id        = aws_cognito_user_pool.chatbot.id
    user_pool_client_id = aws_cognito_user_pool_client.chatbot.id
    region              = data.aws_region.current.region
  })
}
