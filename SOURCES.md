# Source feasibility notes (checked 2026-12-27)

- Taobao Global Open Platform: https://developer.alibaba.com/docs/doc.htm?articleId=121120&docType=1&treeId=735 — access to seller information requires authorization. Documentation is not evidence that we can access market-wide weekly sales. Confirm the actual account permissions and data fields before building a connector.
- Google Trends manual export: https://support.google.com/trends/answer/4365538 — CSV export is available; https://support.google.com/trends/answer/4365533 — low-volume queries can show zero and scores are normalized, not unit sales. Treat as secondary interest signal, not seller counts or China sales. Do not compare separate 0–100 charts as absolute volume.
- Google Trends API: https://developers.google.com/search/apis/trends — alpha access, not guaranteed.
- TikTok Creative Center: https://ads.tiktok.com/resources/help/article/creative-center?redirected=2 — ad creative and product inspiration, not independently verified unit sales. Use only where geographic coverage and terms permit.
- Lebanon panel: no specific local marketplace access or coverage has been verified yet. Define permitted sources and matching procedure with the owner before live collection.
- Claude for Open Source terms: https://www.anthropic.com/claude-for-oss-terms — as checked, GitHub account age of at least two years is a general requirement, along with other criteria. This project should not be pursued solely for that program.
