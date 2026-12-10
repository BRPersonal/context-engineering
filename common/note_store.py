import re

#array of dictionary with keys "note" and "text"
NOTE_STORE = [
    {"doc_id": "note-1", "text": "Checkout latency runbook, updated May 2026. If checkout latency spikes after a deploy, first turn off the newest checkout feature flag, then roll back the latest checkout deploy. Do not restart the Redis cache during business hours."},
    {"doc_id": "note-2", "text": "Postmortem, March 2026. Checkout latency spiked after a deploy added a slow call to the tax service. Rolling back that deploy brought latency back to normal in six minutes."},
    {"doc_id": "note-3", "text": "Checkout feature flags are listed on the flags dashboard. Turning a flag off takes effect within 30 seconds and needs no deploy."},
    {"doc_id": "note-4", "text": "Checkout latency runbook, 2024 version. If checkout latency spikes after a deploy, first restart the Redis cache cluster, then roll back the latest checkout deploy with the old release script."},
    {"doc_id": "note-5", "text": "Search latency runbook. If search latency spikes, scale out the search cluster before you roll back any deploy."},
    {"doc_id": "note-6", "text": "The payments team on-call rotation changes every Monday at 09:00. Page the secondary engineer if the primary does not respond in 10 minutes."},
    {"doc_id": "note-7", "text": "Every incident answer must cite the runbook or postmortem behind each step, such as [note-1]. Steps without a citation are not executed."},
    {"doc_id": "note-8", "text": "Cache guideline. A Redis restart empties the cache, which can double database load for about 20 minutes. Avoid restarts during peak traffic."},
]

# re.findall returns a list leaving out white spaces and punctuations like ?. 
# By wrapping in set, we eliminate duplicates
def tokenize(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

# & is a set operator that returns intersection between two sets
# we use list comprehension to create "scored". It is a list of tuple (common word count,text)
def search_documents(query, top_k=5):
    query_words = tokenize(query)
    scored = [(len(query_words & tokenize(note["text"])), note) for note in NOTE_STORE]
    # print(f"before sorting.scored:\n {scored}")
    scored.sort(key=lambda pair: pair[0], reverse=True)
    # print(f"\nafter sorting.scored:\n{scored}\n-------------------------------\n")
    return [note for score, note in scored[:top_k] if score > 0] #return top-k array of dictionary


if __name__ == "__main__":
    query = "Checkout latency spiked at 14:05. What changed, and what should we roll back?"
    for note in search_documents(query, top_k=5):
        print(note["doc_id"], "|", note["text"][:70] + "...")