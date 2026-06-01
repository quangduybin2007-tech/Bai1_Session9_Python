delivery_orders = ["GE001", "GE002", "GE003-CANCLE"];
delivery_orders.append("GE004");
delivery_orders.insert(0, "GE000")
delivery_orders[1] = "GE002-UPDATE";
delivery_orders.remove("GE003_CANCLE");
end_delivery = delivery_orders.pop(-1);