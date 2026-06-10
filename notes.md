## How does it work?
### So basically: the general flow is like (Music,Image,Video)  are converted into Vector Embeddings (multidimensional- arrays of numbers) and these vector embeddings are then further converted into Vector Database
![alt text](image.png)

### Now just like how in that image above, it's like the comparsion of the vector embeddings of mountain and Beach, but that would be too slow cuz irl there are like thousands/lakhs of dimensions in the array. That's why vector indexing is used for the comparsion.
### Vector indexing: uses something called appropriate nearest neighbour (ANN),these ANN alogrithms quickly finds vectors that are very likely among the closest matches (basically trading a bit of accuracy in return of high speed), Vector database are core features  of RAG where vector database store chunks of articles,documents and knowledge bases as embeddings and when a user asks a question the system finds the relevant text chunks by comparing vector similarity and feeds those to LLMS to generate custom responses

## Word Embedding:
### Basically ML models usually don't process the raw texts(words) so words are first converted into vectors with numbers and then they are compared with each other to find similarities and depending upon like the vector spacing and everything they are compared.
### Heavily used in NLP
### Model is trained to learn Word embedding, learns word relationships and all.

![See how well it's working emotion like happy and sad are exact opposite and apple & orange have a bit similar vector dimensions](image-1.png)
### See how well it's working emotion like happy and sad are exact opposite and apple & orange have a bit similar vector dimensions
### Refer to this: https://youtu.be/L0fmV1mGqrM?si=vMLv1Quwr7r3Fa0F
![alt text](image-3.png)

# FFAISS
## Facebook AI Similarity Search

### ![alt text](image-4.png)
### This saves a lot of time ( basically you have the database, have embedded the words in it to vector spaces but you need library like FFAISS so that you can find the most similar search as fast as you can )
![alt text](image-5.png)

### This is important
![alt text](image-6.png)