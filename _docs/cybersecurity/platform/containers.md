---
title: "What a container shares"
kind: playbook
description: "Read a deployment spec as a list of powers. Constrain runtime identity, storage, network and resource use without breaking the job."
level: Intermediate
time: 16 min
prereqs:
  - /cybersecurity/networks/segmentation/
  - /cybersecurity/endpoints/hardening/
  - /cybersecurity/platform/secrets/
next:
  - /cybersecurity/platform/releases/
---

## The situation

A photo worker has a private filesystem view. A review nevertheless finds it can modify a folder on the host. The team says it runs in a container. What exactly was isolated?

## The way through

### Draw the host underneath

A **container** is a group of processes running with restricted views and resources. Common Linux containers share a host kernel, the core of the operating system. Namespaces provide separate views of things such as processes and network interfaces. Control groups account for and limit resources. A mount deliberately makes storage available inside that view.

Draw two containers above the same host. Put a line from each to the kernel. Draw a second line from the worker to a host directory. A read-only image cannot protect a writable mount layered on top. A socket granting control over the container runtime can confer enormous host authority even when the app has few files.

### Review the job from its requirements

Harbor's decoder needs one input, temporary space, a way to publish a result through a supervised handoff and no network. Read this Kubernetes fragment as a design exercise. It belongs inside a Pod spec and omits image, input and result handoff details.

```yaml
automountServiceAccountToken: false
containers:
  - name: decoder
    securityContext:
      runAsNonRoot: true
      runAsUser: 10001
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true
      capabilities:
        drop: ["ALL"]
      seccompProfile:
        type: RuntimeDefault
    resources:
      requests:
        memory: 128Mi
        cpu: 100m
      limits:
        memory: 256Mi
        cpu: 500m
    volumeMounts:
      - name: scratch
        mountPath: /work
volumes:
  - name: scratch
    emptyDir:
      sizeLimit: 32Mi
```

Read from the top. Avoid mounting an API credential the job never uses. Use a numeric unprivileged user with explicit permissions for its working directory. Remove extra kernel privileges and use the runtime's system-call filter. A read-only root forces the job to declare where it writes.

A request informs scheduling. A limit constrains usage. `500m` means half of a CPU and `256Mi` means 256 × 1,048,576 bytes. The scratch volume lasts for the Pod lifetime, including container restarts. Plan cleanup between jobs. Check how storage limits are enforced and leave disk headroom.

### Prove what the fragment leaves out

The fragment contains no network policy. Apply a default-deny egress policy using a network implementation that enforces it. Verify from a controlled workload with the same labels. Review all matching policies because an additional allow can reopen a route. Check [container networking](/networking/machines/container-networks/) for where packets travel.

| Staging observation | Interpretation | Repair |
| --- | --- | --- |
| Writes outside /work succeed | Root or another mount writable | Inspect effective mounts and identity |
| Decoder cannot create a temporary file | Program still targets a different directory | Configure temporary path and owner |
| Memory termination on ordinary inputs | Budget excludes decoder overhead | Measure peak and adjust concurrency |
| Unexpected API request succeeds | Additional credential or network grant | Inspect injected configuration and effective policy |

Keep image digests, workload labels, restart reasons and network decisions. Alert on a privileged deployment, new host mount or unexpected service account use. If a host boundary might have failed, scope neighbouring workloads and investigate the node with the platform team.

## Practise

An operator proposes a writable host directory to fix a missing font cache. Find a narrower change and a rollback test.

<details class="check" markdown="1">
<summary>Compare your work</summary>

Bake approved fonts into the image and direct the cache to an appropriately sized temporary volume owned by the runtime user. Test the largest supported image, a restart and two jobs with distinct inputs. Check no output from the first appears in the second. Roll back the application change if rendering fails while keeping host access closed.

</details>

A service account token is absent. Can the worker still reach public websites?

<details class="check" markdown="1">
<summary>Compare your work</summary>

Yes, if the network allows it. Service credentials govern authenticated actions. Enforce network restrictions separately and verify an actual denied test destination in staging with matching policy logs.

</details>

## Check yourself

{% include drill.html id="harbor-containers" %}
