library(googlesheets4)

lats <- c()
lons <- c()
ss <- "https://docs.google.com/spreadsheets/d/GOOGLE_DOCUMENT_ID_GOES_HERE/edit"

for (i in seq_along(lats)) {
  
  allen_url <- paste0("https://allencoralatlas.org/atlas/#11.92/", lats[i], "/", lons[i])
  allen_url2 <- paste0("https://allencoralatlas.org/atlas/#7.79/", lats[i], "/", lons[i])
  
  browseURL(allen_url)
  browseURL(allen_url2)
  
  sheet_push_data <- data.frame(
    Link = allen_url,
    latitude = lats[i],
    Longitude = lons[i]
  )
  
  sheet_append(
    ss = ss,
    data = sheet_push_data,
    sheet = "Sample 1"
  )
}
