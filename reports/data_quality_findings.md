

\# CommerceIQ — Data Quality Findings



\## Review Table Investigation



\### Dataset

olist\_order\_reviews\_dataset.csv



\### Findings

\- Total records: 99,224

\- Unique review IDs: 98,410

\- Duplicate review IDs: 789

\- Duplicate (review\_id, order\_id) pairs: 0

\- Unmatched order IDs: 0



\### Reviews Per Order

\- 1 review: 98,126 orders

\- 2 reviews: 543 orders

\- 3 reviews: 4 orders



\### Investigation Conclusion

The review\_id column is not unique.

Duplicated review IDs are associated with different

orders, but their review information is consistent

within each duplicated ID group.



The composite key (review\_id, order\_id) uniquely

identifies every review record.



\### Database Design Decision

Use (review\_id, order\_id) as the composite

primary key for the reviews table.



\### Cleaning Decision

Do not delete these records merely because

review\_id is repeated. Preserve all records.



