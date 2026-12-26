import torch
from torch.nn import functional as F

MOVES = torch.tensor([-2, -1, 1, 2])
TRAIN = torch.tensor([[0, 3], [3, 0], [1, 2], [2, 1]])
NEW = torch.tensor([[i, j] for i in range(4) for j in range(4) if i + j != 3])


def verify(tasks, replies):
    assert replies.shape[-1] == 2 and ((0 <= replies) & (replies < 4)).all()
    wanted = MOVES[tasks].cumsum(-1)[:, None, :]
    actual = MOVES[replies].cumsum(-1)
    ok = actual == wanted
    return ok[..., -1].float(), ok.all(-1).float()


def advantages(scores):
    centred = scores - scores.mean(1, keepdim=True)
    return centred / scores.std(1, keepdim=True, correction=0).clamp_min(1e-6)


def train(mode, seed):
    torch.manual_seed(seed)
    table = torch.randn(4, 4).mul_(0.1).requires_grad_()
    opt = torch.optim.Adam([table], lr=0.12)
    active = 0
    for _ in range(60):
        logp = table[TRAIN].log_softmax(-1)
        if mode == "teacher":
            loss = F.nll_loss(logp.flatten(0, 1), TRAIN.flatten())
        else:
            policy = torch.distributions.Categorical(logits=logp)
            samples = policy.sample((16,))
            paths = samples.transpose(0, 1)
            end, steps = verify(TRAIN, paths)
            reward = end if mode == "end" else steps
            adv = advantages(reward)
            active += int((adv != 0).any(1).sum())
            log_prob = policy.log_prob(samples).sum(-1).T
            loss = -(adv * log_prob).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    chosen = table.detach().argmax(-1)

    def count(tasks):
        end, steps = verify(tasks, chosen[tasks][:, None])
        return int(end.sum()), int(steps.sum())

    print(mode, seed, chosen.tolist(), count(TRAIN), count(NEW), active)


if __name__ == "__main__":
    torch.set_num_threads(1)
    candidate = torch.tensor([[[1, 2], [0, 3], [0, 0]]])
    end, steps = verify(TRAIN[:1], candidate)
    assert end.tolist() == [[1, 1, 0]] and steps.tolist() == [[0, 1, 0]]
    assert not advantages(torch.ones(2, 16)).any()
    for seed in (1, 2, 3):
        for mode in ("teacher", "end", "steps"):
            train(mode, seed)
