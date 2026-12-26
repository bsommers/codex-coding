# Trust boundaries

SEC-002 Review all configuration, manifests, instructions, symlinks, Git settings and selected content before operating on a trusted local checkout. Use a disposable VM for unfamiliar code. Local verify, baseline, revalidate and Verified transitions execute configured programs with user privileges. Child environments are reduced. They still have filesystem and network access.

Runner tools have no shell or URL parameter. The host contacts the Responses endpoint with the environment key, selected files, project instruction chain and milestone. Heuristic secret filtering is incomplete. Inspect all inputs manually. Keep credentials outside the checkout. Treat proposed output as untrusted, including code that CI or developers may later run.

Runner external checks need Linux Bubblewrap with working unprivileged namespaces. They receive a read-only filtered project, system /usr, temporary scratch, private process and network namespaces and a timeout. Dotfiles except harness configuration, common credential directories, symlinks, build trees and local dependencies may be absent. The built-in structure check needs no subprocess. Sandbox setup failures block required checks. No CPU, memory or disk quotas beyond the host's limits. Use a dedicated resource-limited worker.

Require exclusive access during writes. Fingerprints detect ordinary drift, not hostile concurrent writers, changes to ignored trees or symlink targets. Atomic file replacement does not guarantee crash-safe multi-file transactions. Use version control and local backups. Protect runtime records from tampering. Review direct edits before local tests.
