view: market_analysis {
  sql_table_name: `grama-bazaar-arbitrage.grama_bazaar_data.Arbitrage_Insights` ;;

  dimension: date {
    type: date
    sql: ${TABLE}.date ;;
  }

  dimension: market_name {
    type: string
    sql: ${TABLE}.market_name ;;
  }

  dimension: product {
    type: string
    sql: ${TABLE}.product ;;
  }

  dimension: latitude {
    type: number
    sql: ${TABLE}.latitude ;;
    hidden: yes
  }

  dimension: longitude {
    type: number
    sql: ${TABLE}.longitude ;;
    hidden: yes
  }

  dimension: market_location {
    type: location
    sql_latitude: ${latitude} ;;
    sql_longitude: ${longitude} ;;
  }

  dimension: entry_fee {
    type: number
    sql: ${TABLE}.entry_fee ;;
    value_format_name: currency_inr
  }

  dimension: distance_km {
    type: number
    sql: ${TABLE}.distance_km ;;
  }

  parameter: fuel_rate {
    type: number
    default_value: "100"
  }

  parameter: quantity_kg {
    type: number
    default_value: "500"
  }

  dimension: price_per_kg {
    type: number
    sql: ${TABLE}.price_per_kg ;;
    value_format_name: decimal_2
  }

  dimension: dynamic_net_profit {
    type: number
    sql: (${TABLE}.price_per_kg * {% parameter quantity_kg %}) - (${TABLE}.distance_km * {% parameter fuel_rate %}) - ${TABLE}.entry_fee ;;
    value_format_name: decimal_2
  }

  measure: average_net_profit {
    type: avg
    sql: ${dynamic_net_profit} ;;
    value_format_name: decimal_2
  }

  measure: max_net_profit {
    type: max
    sql: ${dynamic_net_profit} ;;
    value_format_name: decimal_2
  }
}
