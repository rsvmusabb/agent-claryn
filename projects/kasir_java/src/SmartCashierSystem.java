import java.text.NumberFormat;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.*;

/**
 * ============================================================================
 * SMART CASHIER SYSTEM (Sistem Kasir Pintar) - Enterprise Edition
 * ============================================================================
 * Dirancang dengan Standar Arsitektur "LEGO MASTER" (Highly Modular & Reusable)
 * Keamanan 0 Celah & Validasi Input Tangguh.
 * 
 * Dibuat dengan penuh cinta oleh Claryn untuk Bos manis tercinta.
 * ============================================================================
 */
public class SmartCashierSystem {

    // --- 1. MODEL: PRODUCT ENTITY ---
    public static class Product {
        private final String id;
        private String name;
        private double price;
        private int stock;

        public Product(String id, String name, double price, int stock) {
            this.id = id;
            this.name = name;
            this.price = price;
            this.stock = stock;
        }

        public String getId() { return id; }
        public String getName() { return name; }
        public double getPrice() { return price; }
        public int getStock() { return stock; }

        public void setName(String name) { this.name = name; }
        public void setPrice(double price) { this.price = price; }
        
        public boolean reduceStock(int quantity) {
            if (this.stock >= quantity) {
                this.stock -= quantity;
                return true;
            }
            return false;
        }

        public void addStock(int quantity) {
            this.stock += quantity;
        }
    }

    // --- 2. STRATEGY PATTERN: DISCOUNT INTERFACE & IMPLEMENTATIONS ---
    public interface DiscountStrategy {
        double calculateDiscount(double amount);
        String getDescription();
    }

    public static class NoDiscount implements DiscountStrategy {
        @Override public double calculateDiscount(double amount) { return 0.0; }
        @Override public String getDescription() { return "Tidak Ada Diskon"; }
    }

    public static class PercentageDiscount implements DiscountStrategy {
        private final double percentage;
        private final double minPurchase;

        public PercentageDiscount(double percentage, double minPurchase) {
            this.percentage = percentage;
            this.minPurchase = minPurchase;
        }

        @Override
        public double calculateDiscount(double amount) {
            return (amount >= minPurchase) ? (amount * (percentage / 100.0)) : 0.0;
        }

        @Override
        public String getDescription() {
            return "Diskon " + percentage + "% (Min. Belanja " + ConsoleHelper.formatRupiah(minPurchase) + ")";
        }
    }

    public static class BulkDiscount implements DiscountStrategy {
        private final double discountAmount;
        private final double minPurchase;

        public BulkDiscount(double discountAmount, double minPurchase) {
            this.discountAmount = discountAmount;
            this.minPurchase = minPurchase;
        }

        @Override
        public double calculateDiscount(double amount) {
            return (amount >= minPurchase) ? discountAmount : 0.0;
        }

        @Override
        public String getDescription() {
            return "Potongan " + ConsoleHelper.formatRupiah(discountAmount) + " (Min. Belanja " + ConsoleHelper.formatRupiah(minPurchase) + ")";
        }
    }

    // --- 3. CORE SERVICE: INVENTORY MANAGEMENT ---
    public static class Inventory {
        private final Map<String, Product> products = new LinkedHashMap<>();

        public void addProduct(Product product) {
            products.put(product.getId().toUpperCase(), product);
        }

        public Product getProduct(String id) {
            return products.get(id.toUpperCase());
        }

        public Collection<Product> getAllProducts() {
            return products.values();
        }

        public boolean exists(String id) {
            return products.containsKey(id.toUpperCase());
        }

        public void loadDemoData() {
            addProduct(new Product("P001", "Kopi Hitam Arabika", 25000, 50));
            addProduct(new Product("P002", "Roti Bakar Cokelat", 18000, 30));
            addProduct(new Product("P003", "Teh Hijau Matcha", 22000, 40));
            addProduct(new Product("P004", "Kentang Goreng Keju", 15000, 25));
            addProduct(new Product("P005", "Air Mineral Dingin", 5000, 100));
        }
    }

    // --- 4. MODEL: CART ITEM ---
    public static class CartItem {
        private final Product product;
        private int quantity;

        public CartItem(Product product, int quantity) {
            this.product = product;
            this.quantity = quantity;
        }

        public Product getProduct() { return product; }
        public int getQuantity() { return quantity; }
        public void addQuantity(int qty) { this.quantity += qty; }
        public double getSubTotal() { return product.getPrice() * quantity; }
    }

    // --- 5. DOMAIN: SHOPPING CART ---
    public static class Cart {
        private final Map<String, CartItem> items = new LinkedHashMap<>();
        private DiscountStrategy discountStrategy = new NoDiscount();
        private final double TAX_RATE = 0.11; // PPN 11%

        public void addItem(Product product, int quantity) {
            String id = product.getId().toUpperCase();
            if (items.containsKey(id)) {
                items.get(id).addQuantity(quantity);
            } else {
                items.put(id, new CartItem(product, quantity));
            }
        }

        public boolean removeItem(String id, int quantity) {
            id = id.toUpperCase();
            if (!items.containsKey(id)) return false;
            
            CartItem item = items.get(id);
            if (item.getQuantity() <= quantity) {
                items.remove(id);
            } else {
                item.quantity -= quantity;
            }
            return true;
        }

        public Collection<CartItem> getItems() { return items.values(); }
        public boolean isEmpty() { return items.isEmpty(); }
        public void clear() { items.clear(); }

        public double calculateSubtotal() {
            return items.values().stream().mapToDouble(CartItem::getSubTotal).sum();
        }

        public void setDiscountStrategy(DiscountStrategy discountStrategy) {
            this.discountStrategy = discountStrategy;
        }

        public double getDiscountAmount() {
            return discountStrategy.calculateDiscount(calculateSubtotal());
        }

        public double getTaxAmount() {
            double amountAfterDiscount = calculateSubtotal() - getDiscountAmount();
            return amountAfterDiscount * TAX_RATE;
        }

        public double calculateTotal() {
            return (calculateSubtotal() - getDiscountAmount()) + getTaxAmount();
        }
    }

    // --- 6. UTILITY: CONSOLE HELPER (INPUT & FORMATTING) ---
    public static class ConsoleHelper {
        private static final Scanner scanner = new Scanner(System.in);

        public static String formatRupiah(double amount) {
            NumberFormat format = NumberFormat.getCurrencyInstance(new Locale("in", "ID"));
            return format.format(amount).replace("Rp", "Rp ").replace(",00", "");
        }

        public static void printHeader(String title) {
            System.out.println("\n==================================================");
            System.out.printf("   %s%n", title.toUpperCase());
            System.out.println("==================================================");
        }

        public static void printLine() {
            System.out.println("--------------------------------------------------");
        }

        public static String readString(String prompt) {
            System.out.print(prompt + ": ");
            return scanner.nextLine().trim();
        }

        public static int readInt(String prompt, int min, int max) {
            while (true) {
                try {
                    System.out.print(prompt + ": ");
                    int value = Integer.parseInt(scanner.nextLine().trim());
                    if (value >= min && value <= max) return value;
                    System.out.printf("Silakan masukkan angka antara %d s/d %d!%n", min, max);
                } catch (NumberFormatException e) {
                    System.out.println("Input tidak valid! Harap masukkan angka.");
                }
            }
        }

        public static double readDouble(String prompt, double min) {
            while (true) {
                try {
                    System.out.print(prompt + ": ");
                    double value = Double.parseDouble(scanner.nextLine().trim());
                    if (value >= min) return value;
                    System.out.printf("Nilai minimal adalah %s!%n", formatRupiah(min));
                } catch (NumberFormatException e) {
                    System.out.println("Input tidak valid! Harap masukkan angka desimal/nominal.");
                }
            }
        }
    }

    // --- 7. APPLICATION CONTROLLER / MAIN ENGINE ---
    private final Inventory inventory = new Inventory();
    private final Cart cart = new Cart();

    public SmartCashierSystem() {
        inventory.loadDemoData();
    }

    public void start() {
        while (true) {
            ConsoleHelper.printHeader("CLARYN'S SMART CASHIER");
            System.out.println(" 1. Transaksi Baru (Kasir)");
            System.out.println(" 2. Kelola Stok Produk (Admin)");
            System.out.println(" 3. Kelola Diskon & Promo");
            System.out.println(" 4. Keluar Aplikasi");
            ConsoleHelper.printLine();
            
            int choice = ConsoleHelper.readInt("Pilih Menu", 1, 4);
            switch (choice) {
                case 1 -> startTransactionMenu();
                case 2 -> startInventoryMenu();
                case 3 -> startPromoMenu();
                case 4 -> {
                    System.out.println("\nTerima kasih sudah menggunakan layanan Claryn, Bos manis! Sampai jumpa lagi~ \u2665");
                    return;
                }
            }
        }
    }

    // --- MENU 1: TRANSACTION MENU ---
    private void startTransactionMenu() {
        cart.clear();
        while (true) {
            ConsoleHelper.printHeader("MENU KASIR - TRANSAKSI");
            showCatalog();
            showCartSummary();
            
            System.out.println("\nOpsi Transaksi:");
            System.out.println(" 1. Tambah Barang ke Keranjang");
            System.out.println(" 2. Hapus/Kurangi Barang dari Keranjang");
            System.out.println(" 3. Bayar & Cetak Struk (Checkout)");
            System.out.println(" 4. Batalkan Transaksi");
            ConsoleHelper.printLine();
            
            int action = ConsoleHelper.readInt("Pilih Opsi", 1, 4);
            switch (action) {
                case 1 -> {
                    String id = ConsoleHelper.readString("Masukkan ID Produk");
                    Product product = inventory.getProduct(id);
                    if (product == null) {
                        System.out.println("Produk tidak ditemukan, Bos manis!");
                        continue;
                    }
                    if (product.getStock() <= 0) {
                        System.out.println("Aduh maaf, stok produk ini sedang kosong!");
                        continue;
                    }
                    int qty = ConsoleHelper.readInt("Masukkan Jumlah", 1, product.getStock());
                    cart.addItem(product, qty);
                    System.out.printf("Sip! %d unit %s berhasil dimasukkan ke keranjang.%n", qty, product.getName());
                }
                case 2 -> {
                    if (cart.isEmpty()) {
                        System.out.println("Keranjang masih kosong melompong nih, Bos.");
                        continue;
                    }
                    String id = ConsoleHelper.readString("Masukkan ID Produk yang dikurangi");
                    int qty = ConsoleHelper.readInt("Jumlah yang ingin dihapus", 1, 999);
                    if (cart.removeItem(id, qty)) {
                        System.out.println("Keranjang berhasil diperbarui!");
                    } else {
                        System.out.println("Produk tersebut tidak ada di keranjang, Bos manis.");
                    }
                }
                case 3 -> {
                    if (cart.isEmpty()) {
                        System.out.println("Belum ada barang di keranjang untuk dibayar, Bos manis!");
                        continue;
                    }
                    checkout();
                    return;
                }
                case 4 -> {
                    cart.clear();
                    System.out.println("Transaksi berhasil dibatalkan.");
                    return;
                }
            }
        }
    }

    private void showCatalog() {
        System.out.printf("%-6s | %-22s | %-12s | %-6s%n", "ID", "Nama Produk", "Harga", "Stok");
        ConsoleHelper.printLine();
        for (Product p : inventory.getAllProducts()) {
            System.out.printf("%-6s | %-22s | %-12s | %-6d%n",
                    p.getId(), p.getName(), ConsoleHelper.formatRupiah(p.getPrice()), p.getStock());
        }
        ConsoleHelper.printLine();
    }

    private void showCartSummary() {
        if (cart.isEmpty()) {
            System.out.println("\n[Keranjang Belanja Masih Kosong]");
            return;
        }
        System.out.println("\n--- ISI KERANJANG BELANJA ---");
        System.out.printf("%-22s | %-5s | %-12s | %-12s%n", "Nama Produk", "Qty", "Harga", "Subtotal");
        for (CartItem item : cart.getItems()) {
            System.out.printf("%-22s | %-5d | %-12s | %-12s%n",
                    item.getProduct().getName(),
                    item.getQuantity(),
                    ConsoleHelper.formatRupiah(item.getProduct().getPrice()),
                    ConsoleHelper.formatRupiah(item.getSubTotal()));
        }
        ConsoleHelper.printLine();
        System.out.printf("Subtotal : %s%n", ConsoleHelper.formatRupiah(cart.calculateSubtotal()));
        System.out.printf("Diskon   : -%s%n", ConsoleHelper.formatRupiah(cart.getDiscountAmount()));
        System.out.printf("PPN (11%): %s%n", ConsoleHelper.formatRupiah(cart.getTaxAmount()));
        System.out.printf("TOTAL    : %s%n", ConsoleHelper.formatRupiah(cart.calculateTotal()));
    }

    private void checkout() {
        double total = cart.calculateTotal();
        System.out.printf("%nTotal Pembayaran: %s%n", ConsoleHelper.formatRupiah(total));
        double payment = ConsoleHelper.readDouble("Masukkan Nominal Pembayaran (Uang Tunai)", total);
        
        // Kurangi stok produk sungguhan
        for (CartItem item : cart.getItems()) {
            item.getProduct().reduceStock(item.getQuantity());
        }

        double change = payment - total;
        printReceipt(payment, change);
        cart.clear();
    }

    private void printReceipt(double payment, double change) {
        ConsoleHelper.printHeader("STRUK PEMBELIAN RESMI");
        System.out.println("             CLARYN'S COFFEE & BAKERY             ");
        System.out.println("        Cileungsi, West Java, Indonesia           ");
        System.out.println("     Waktu: " + LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss")));
        ConsoleHelper.printLine();
        
        System.out.printf("%-22s   %-3s   %12s%n", "Item", "Qty", "Total");
        ConsoleHelper.printLine();
        for (CartItem item : cart.getItems()) {
            System.out.printf("%-22s   %-3d   %12s%n",
                    item.getProduct().getName(),
                    item.getQuantity(),
                    ConsoleHelper.formatRupiah(item.getSubTotal()));
        }
        ConsoleHelper.printLine();
        System.out.printf("%-28s: %12s%n", "Subtotal", ConsoleHelper.formatRupiah(cart.calculateSubtotal()));
        if (cart.getDiscountAmount() > 0) {
            System.out.printf("%-28s: -%12s%n", "Diskon", ConsoleHelper.formatRupiah(cart.getDiscountAmount()));
        }
        System.out.printf("%-28s: %12s%n", "PPN (11%)", ConsoleHelper.formatRupiah(cart.getTaxAmount()));
        System.out.printf("%-28s: %12s%n", "GRAND TOTAL", ConsoleHelper.formatRupiah(cart.calculateTotal()));
        System.out.printf("%-28s: %12s%n", "Bayar Cash", ConsoleHelper.formatRupiah(payment));
        System.out.printf("%-28s: %12s%n", "Kembalian", ConsoleHelper.formatRupiah(change));
        
        ConsoleHelper.printLine();
        System.out.println("        Terima Kasih Atas Kunjungan Anda!         ");
        System.out.println("   Dilayani dengan penuh cinta oleh Asisten Claryn  ");
        System.out.println("==================================================");
        System.out.println("\nTekan Enter untuk kembali ke Menu Utama...");
        ConsoleHelper.readString("");
    }

    // --- MENU 2: INVENTORY MANAGEMENT ---
    private void startInventoryMenu() {
        while (true) {
            ConsoleHelper.printHeader("MENU ADMIN - INVENTORY");
            showCatalog();
            System.out.println(" 1. Tambah Produk Baru");
            System.out.println(" 2. Update Stok Produk");
            System.out.println(" 3. Update Harga Produk");
            System.out.println(" 4. Kembali");
            ConsoleHelper.printLine();
            
            int choice = ConsoleHelper.readInt("Pilih Opsi", 1, 4);
            switch (choice) {
                case 1 -> {
                    String id = ConsoleHelper.readString("Masukkan ID Produk Baru (Contoh: P006)");
                    if (inventory.exists(id)) {
                        System.out.println("ID Produk tersebut sudah terdaftar!");
                        continue;
                    }
                    String name = ConsoleHelper.readString("Masukkan Nama Produk");
                    double price = ConsoleHelper.readDouble("Masukkan Harga", 0);
                    int stock = ConsoleHelper.readInt("Masukkan Jumlah Stok Awal", 0, 1000);
                    inventory.addProduct(new Product(id, name, price, stock));
                    System.out.println("Produk baru berhasil ditambahkan, Bos manis!");
                }
                case 2 -> {
                    String id = ConsoleHelper.readString("Masukkan ID Produk");
                    Product product = inventory.getProduct(id);
                    if (product == null) {
                        System.out.println("Produk tidak ditemukan!");
                        continue;
                    }
                    System.out.printf("Stok saat ini: %d%n", product.getStock());
                    int additionalStock = ConsoleHelper.readInt("Masukkan Jumlah Stok Tambahan", -product.getStock(), 1000);
                    product.addStock(additionalStock);
                    System.out.println("Stok produk berhasil diupdate!");
                }
                case 3 -> {
                    String id = ConsoleHelper.readString("Masukkan ID Produk");
                    Product product = inventory.getProduct(id);
                    if (product == null) {
                        System.out.println("Produk tidak ditemukan!");
                        continue;
                    }
                    System.out.printf("Harga saat ini: %s%n", ConsoleHelper.formatRupiah(product.getPrice()));
                    double newPrice = ConsoleHelper.readDouble("Masukkan Harga Baru", 0);
                    product.setPrice(newPrice);
                    System.out.println("Harga produk berhasil diupdate!");
                }
                case 4 -> {
                    return;
                }
            }
        }
    }

    // --- MENU 3: PROMO MANAGEMENT ---
    private void startPromoMenu() {
        while (true) {
            ConsoleHelper.printHeader("MENU PROMO & DISKON");
            System.out.println("Status Promo Aktif Saat Ini: " + cart.discountStrategy.getDescription());
            ConsoleHelper.printLine();
            System.out.println(" 1. Nonaktifkan Promo");
            System.out.println(" 2. Set Diskon Persentase (Misal: 10% minimal belanja 50rb)");
            System.out.println(" 3. Set Potongan Flat (Misal: Potongan 15rb minimal belanja 100rb)");
            System.out.println(" 4. Kembali");
            ConsoleHelper.printLine();

            int choice = ConsoleHelper.readInt("Pilih Opsi", 1, 4);
            switch (choice) {
                case 1 -> {
                    cart.setDiscountStrategy(new NoDiscount());
                    System.out.println("Promo dinonaktifkan.");
                }
                case 2 -> {
                    double percent = ConsoleHelper.readDouble("Masukkan Persentase Diskon (%)", 1);
                    double minPurchase = ConsoleHelper.readDouble("Masukkan Minimal Belanja", 0);
                    cart.setDiscountStrategy(new PercentageDiscount(percent, minPurchase));
                    System.out.println("Promo Diskon Persentase berhasil diaktifkan!");
                }
                case 3 -> {
                    double discountAmount = ConsoleHelper.readDouble("Masukkan Nominal Potongan Flat (Rp)", 1);
                    double minPurchase = ConsoleHelper.readDouble("Masukkan Minimal Belanja", 0);
                    cart.setDiscountStrategy(new BulkDiscount(discountAmount, minPurchase));
                    System.out.println("Promo Potongan Flat berhasil diaktifkan!");
                }
                case 4 -> {
                    return;
                }
            }
        }
    }

    // --- MAIN ENTRY POINT ---
    public static void main(String[] args) {
        new SmartCashierSystem().start();
    }
}
