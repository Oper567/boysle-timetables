# Deploys all 6 timetable Django projects sequentially to Vercel
$projects = @(
    "c:\Users\HP\boysle",
    "c:\Users\HP\boysle\person1_timetable",
    "c:\Users\HP\boysle\person2_timetable",
    "c:\Users\HP\boysle\person3_timetable",
    "c:\Users\HP\boysle\person4_timetable",
    "c:\Users\HP\boysle\person5_timetable",
    "c:\Users\HP\boysle\person6_timetable"
)

foreach ($dir in $projects) {
    Write-Host "`n=== Deploying $dir ===" -ForegroundColor Cyan
    vercel deploy $dir --yes --prod
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Failed to deploy $dir. Check internet connectivity to api.vercel.com." -ForegroundColor Red
        exit 1
    }
}

Write-Host "`nAll 6 projects deployed successfully!" -ForegroundColor Green
