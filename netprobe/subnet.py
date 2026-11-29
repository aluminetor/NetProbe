from ipaddress import ip_network

def describe(cidr):
    network = ip_network(cidr, strict=False)
    return {
        "network": str(network.network_address),
        "prefix": network.prefixlen,
        "netmask": str(network.netmask),
        "last_address": str(network[-1]),
        "addresses": network.num_addresses,
        "version": network.version,
    }
