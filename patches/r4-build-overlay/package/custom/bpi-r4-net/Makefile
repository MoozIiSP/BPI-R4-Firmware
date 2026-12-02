include $(TOPDIR)/rules.mk

PKG_NAME:=bpi-r4-net
PKG_VERSION:=1.0
PKG_RELEASE:=1

include $(INCLUDE_DIR)/package.mk

define Package/bpi-r4-net
  SECTION:=net
  CATEGORY:=Network
  TITLE:=BPI-R4 DNS split defaults (dnsmasq -> mihomo fake-ip)
  DEPENDS:=+dnsmasq-full +nikki
  PKGARCH:=all
endef

define Package/bpi-r4-net/description
 First-boot defaults that make dnsmasq the single LAN resolver:
 domestic names resolve normally, everything else goes to mihomo
 (nikki) for fake-ip + anti-poisoning. No fallback upstream on
 purpose - a fallback returns real IPs and breaks domain-based rules.
endef

define Build/Compile
endef

define Package/bpi-r4-net/install
	$(INSTALL_DIR) $(1)/etc/uci-defaults
	$(INSTALL_BIN) ./files/etc/uci-defaults/95-dns-split $(1)/etc/uci-defaults/95-dns-split
	$(INSTALL_DIR) $(1)/usr/sbin
	$(INSTALL_BIN) ./files/usr/sbin/dns-china-list $(1)/usr/sbin/dns-china-list
endef

$(eval $(call BuildPackage,bpi-r4-net))
