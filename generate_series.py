#!/usr/bin/env python3

series_list = [
    "June 2024",
    "June 2023",
    "November 2023",
    "June 2022",
    "January 2022",
    "November 2021",
    "June 2021",
    "January 2021",
    "November 2020",
    "January 2020",
    "June 2019",
    "January 2019",
    "June 2018"
]

def generate_series_html(series_name):
    # Check if collapsed or not (first one open, rest collapsed)
    collapsed_class = "collapsed"
    
    return f'''
		<!-- {series_name} -->
		<div class="series-section {collapsed_class}" data-series="{series_name.lower().replace(' ', '-')}">
			<div class="series-header">
				<h2>{series_name}</h2>
				<span class="toggle-icon">▼</span>
			</div>
			<div class="series-content">
				<div class="paper-group">
					<h3>Paper 1</h3>
					<table class="paper-table">
						<thead>
							<tr>
								<th>Paper</th>
								<th>Question Paper</th>
								<th>Mark Scheme</th>
								<th>Examiner Report</th>
							</tr>
						</thead>
						<tbody>
							<tr class="foundation-row">
								<td><span class="tier-badge tier-foundation">1F</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper1F-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper1F-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper1F-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
							<tr class="foundation-row">
								<td><span class="tier-badge tier-foundation">1FR</span><span class="tier-badge tier-r">R</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper1FR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper1FR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper1FR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
							<tr class="higher-row">
								<td><span class="tier-badge tier-higher">1H</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper1H-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper1H-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper1H-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
							<tr class="higher-row">
								<td><span class="tier-badge tier-higher">1HR</span><span class="tier-badge tier-r">R</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper1HR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper1HR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper1HR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
						</tbody>
					</table>
				</div>

				<div class="paper-group">
					<h3>Paper 2</h3>
					<table class="paper-table">
						<thead>
							<tr>
								<th>Paper</th>
								<th>Question Paper</th>
								<th>Mark Scheme</th>
								<th>Examiner Report</th>
							</tr>
						</thead>
						<tbody>
							<tr class="foundation-row">
								<td><span class="tier-badge tier-foundation">2F</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper2F-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper2F-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper2F-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
							<tr class="foundation-row">
								<td><span class="tier-badge tier-foundation">2FR</span><span class="tier-badge tier-r">R</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper2FR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper2FR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper2FR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
							<tr class="higher-row">
								<td><span class="tier-badge tier-higher">2H</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper2H-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper2H-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper2H-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
							<tr class="higher-row">
								<td><span class="tier-badge tier-higher">2HR</span><span class="tier-badge tier-r">R</span></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Question-paper/Questionpaper-Paper2HR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Mark-scheme/Markscheme-Paper2HR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
								<td><a href="Past papers edexcel/International GCSE-Mathematics A (2016) (Current)-{series_name}.pastpapers/Examiner-report/Examinerreport-Paper2HR-{series_name}.pdf" class="download-btn" target="_blank"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>Download</a></td>
							</tr>
						</tbody>
					</table>
				</div>
			</div>
		</div>
'''

# Generate all series HTML
for series in series_list:
    print(generate_series_html(series))

