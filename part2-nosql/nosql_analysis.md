# NoSQL Analysis for FlexiMart Product Catalog

## Section A: Limitations of RDBMS
Relational databases like MySQL are designed for structured, tabular data with a fixed schema. This becomes a limitation when dealing with highly diverse products, each having different attributes (e.g., laptops with RAM/processor, shoes with size/color). Frequent schema changes are required to accommodate new product types, which can be complex and error-prone. Storing customer reviews as nested data is also difficult, as RDBMSs do not natively support hierarchical or array data types. This leads to complex join tables and performance issues when querying nested information.

## Section B: NoSQL Benefits
MongoDB, a NoSQL document database, solves these problems with its flexible schema. Each product can have its own set of attributes, stored as JSON documents, without requiring schema changes. Embedded documents allow reviews to be stored directly within product records, making queries for product details and reviews efficient. MongoDB also supports horizontal scalability, enabling the database to handle large volumes of diverse product data and high traffic by distributing data across multiple servers.

## Section C: Trade-offs
Two disadvantages of using MongoDB instead of MySQL are: (1) Lack of strong ACID compliance, which may lead to data consistency issues in complex transactions; and (2) More challenging to perform complex multi-document joins and analytics, as MongoDB is optimized for flexible, hierarchical data rather than relational queries.