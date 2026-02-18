from pyteal import *

def approval_program():
    candidate1 = Bytes("candidate1_votes")
    candidate2 = Bytes("candidate2_votes")
    voted = Bytes("voted")

    on_create = Seq(
        App.globalPut(candidate1, Int(0)),
        App.globalPut(candidate2, Int(0)),
        Return(Int(1))
    )

    on_vote_candidate1 = Seq(
        Assert(App.localGet(Txn.sender(), voted) == Int(0)),
        App.globalPut(candidate1, App.globalGet(candidate1) + Int(1)),
        App.localPut(Txn.sender(), voted, Int(1)),
        Return(Int(1))
    )

    on_vote_candidate2 = Seq(
        Assert(App.localGet(Txn.sender(), voted) == Int(0)),
        App.globalPut(candidate2, App.globalGet(candidate2) + Int(1)),
        App.localPut(Txn.sender(), voted, Int(1)),
        Return(Int(1))
    )

    program = Cond(
    [Txn.application_id() == Int(0), on_create],
    [Txn.on_completion() == OnComplete.OptIn, Return(Int(1))],
    [
        Txn.on_completion() == OnComplete.NoOp,
        Cond(
            [Txn.application_args[0] == Bytes("vote1"), on_vote_candidate1],
            [Txn.application_args[0] == Bytes("vote2"), on_vote_candidate2],
        ),
    ],
)
    return program


def clear_program():
    return Return(Int(1))


if __name__ == "__main__":
    with open("approval.teal", "w") as f:
        f.write(compileTeal(approval_program(), Mode.Application, version=8))

    with open("clear.teal", "w") as f:
        f.write(compileTeal(clear_program(), Mode.Application, version=8))
