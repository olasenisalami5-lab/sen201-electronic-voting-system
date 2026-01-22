voters = {}
votes = {"Candidate A": 0, "Candidate B": 0}

def register_voter(voter_id):
    if voter_id not in voters:
        voters[voter_id] = False
        print("Voter registered successfully.")
    else:
        print("Voter already registered.")

def vote(voter_id, candidate):
    if voters.get(voter_id) == False:
        votes[candidate] += 1
        voters[voter_id] = True
        print("Vote cast successfully.")
    else:
        print("You have already voted.")

def display_results():
    print("Election Results:")
    for candidate, count in votes.items():
        print(candidate, ":", count)

register_voter("V001")
vote("V001", "Candidate A")
display_results()
