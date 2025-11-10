<template>
	<div class="home-content" :style="{'backgroundImage': indexBgUrl?`url(${$base.url + indexBgUrl})`:''}">
		<!-- title -->
		<div id="home-title" class="home-title animate__animated">
			<div class="titles" >
				<span>Welcome& To Use</span>
				{{this.$project.projectName}}
			</div>
		</div>
		<!-- statis -->
		<div class="statis-box">
			<div id="statis1" class="statis1 animate__animated" v-if="isAuth('orders','Main Total number of pages')">
				<div class="left">
					<span class="icon iconfont icon-liulan12"></span>
				</div>
				<div class="right">
					<div class="num">{{ordersCount}}</div>
					<div class="name">订单信息总数</div>
				</div>
			</div>
		</div>
		<!-- statis -->
		<div id="news-box" class="news-box animate__animated">
			<div class="news-title">
				Announcement and Information
			</div>
			<div class="news-list">
				<div class="news-item" v-for="(item,index) in newsList" :index="index" @click="newsDetailClick(item)">
					<div class="news-text">
						{{item.title}}
					</div>
					<div class="news-img-box">
						<img :src="$base.url + item.picture" alt="">
					</div>
					<div class="news-desc">
						{{item.introduction}}
					</div>
					<div class="news-time">
						{{item.addtime}}
					</div>
				</div>
			</div>
		</div>
		<el-dialog :visible.sync="newsVisible" title="Announcement and Information" :append-to-body="true" width="60%">
			<div style="width: 100%;text-align: center;font-size: 20px;color: #000;padding: 0 0 20px;font-weight: bold;">{{newsDetail.title}}</div>
			<div style="width: 100%;">
				<div class="ql-snow ql-editor" v-html="newsDetail.content"></div>
			</div>
		</el-dialog>
		<!-- 日历 -->
		<div id="calendar" class="calendar animate__animated">
			<div class="option">
				<div class="pyear" @click="pyear"><span class="icon iconfont icon-fanhui"></span>上一年</div>
				<div class="pmonth" @click="pmonth"><span class="icon iconfont icon-fanhui"></span>上一月</div>
				<div class="date-box">
					<div class="year">{{this.year}}年</div>
					<div class="month">{{this.month}}月</div>
				</div>
				<div class="nmonth" @click="nmonth">下一月<span class="icon iconfont icon-jinru"></span></div>
				<div class="nyear" @click="nyear">下一年<span class="icon iconfont icon-jinru"></span></div>
			</div>
			<table v-if="this.weeks.length">
				<thead>
					<tr>
						<th v-for="item,index in this.heads" :key="index">{{item}}</th>
					</tr>
				</thead>
				<tbody>
					<tr v-for="week,index in this.weeks" :key="index">
						<td v-for="day,key in week.days" :key="key" :class="{other: day.isOther, festival: day.isFestival, today: day.isToday, rest: day.isRest}">
							<div class="text">
								<div class="new">{{day.day}}</div>
								<div class="old">{{day.text}}</div>
							</div>
						</td>
					</tr>
				</tbody>
			</table>
		</div>
	
		<!-- echarts -->
		<!-- 8 -->
		<div class="type8">
			<div class="echarts1 animate__animated" v-if="isAuth('orders','Main Total number of pages',2)">
				<div id="ordersChart1" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts2 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<div id="ordersChart2" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts3 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<div id="ordersChart3" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts4 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<div id="ordersChart4" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts5 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<el-select
					v-if="changeStatQuery(['users'])"
					v-model="orderschartQuery5.goodname" placeholder="Product Name" @change="ordersChat5" clearable>
					<el-option v-for="item in ordersChartOptions5" :label="item" :value="item"></el-option>
				</el-select>
				<div id="ordersChart5" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts6 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<el-select
					v-if="changeStatQuery(['users'])"
					v-model="orderschartQuery6.goodname" placeholder="Product Name" @change="ordersChat6" clearable>
					<el-option v-for="item in ordersChartOptions6" :label="item" :value="item"></el-option>
				</el-select>
				<div id="ordersChart6" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts7 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<el-select
					v-if="changeStatQuery(['users'])"
					v-model="orderschartQuery7.goodname" placeholder="Product Name" @change="ordersChat7" clearable>
					<el-option v-for="item in ordersChartOptions7" :label="item" :value="item"></el-option>
				</el-select>
				<div id="ordersChart7" style="width: 100%;height: 100%"></div>
			</div>
			<div class="echarts8 animate__animated" v-if="isAuth('orders','Main Page statistics',2)">
				<el-select
					v-if="changeStatQuery(['users'])"
					v-model="orderschartQuery8.goodname" placeholder="Product Name" @change="ordersChat8" clearable>
					<el-option v-for="item in ordersChartOptions8" :label="item" :value="item"></el-option>
				</el-select>
				<div id="ordersChart8" style="width: 100%;height: 100%"></div>
			</div>
		</div>
		<!-- echarts -->
	</div>
</template>
<script>
import 'animate.css'
//8
import router from '@/router/router-static'
import * as echarts from 'echarts'
export default {
	data() {
		return {
			ordersCount: 0,
			orderschartQuery5: {},
			ordersChartOptions5: [],
			orderschartQuery6: {},
			ordersChartOptions6: [],
			orderschartQuery7: {},
			ordersChartOptions7: [],
			orderschartQuery8: {},
			ordersChartOptions8: [],
			// 日历
			year: 2023,
			month: 6,
			heads: ['一', '二', '三', '四', '五', '六', '日'],
			weeks: [],
			now: Solar.fromDate(new Date()),
			line: {"backgroundColor":"transparent","yAxis":{"axisLabel":{"borderType":"solid","rotate":0,"padding":0,"shadowOffsetX":0,"margin":15,"backgroundColor":"transparent","borderColor":"#000","shadowOffsetY":0,"color":"#333","shadowBlur":0,"show":true,"inside":false,"ellipsis":"...","overflow":"none","borderRadius":0,"borderWidth":0,"width":"","fontSize":12,"lineHeight":24,"shadowColor":"transparent","fontWeight":"normal","height":""},"axisTick":{"show":true,"length":5,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"inside":false},"splitLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#666","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":true},"minInterval":1,"axisLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":true},"splitArea":{"show":false,"areaStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"rgba(25,25,25,0.3)","opacity":1,"shadowBlur":10,"shadowColor":"rgba(0,0,0,.5)"}}},"xAxis":{"axisLabel":{"borderType":"solid","rotate":30,"padding":0,"shadowOffsetX":0,"margin":10,"backgroundColor":"transparent","borderColor":"#000","shadowOffsetY":0,"color":"#333","shadowBlur":0,"show":true,"inside":false,"ellipsis":"...","overflow":"truncate","borderRadius":0,"borderWidth":0,"width":120,"interval":0,"fontSize":12,"lineHeight":24,"shadowColor":"transparent","fontWeight":"normal","height":""},"axisTick":{"show":true,"length":5,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"inside":false},"splitLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":false},"axisLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":true},"splitArea":{"show":false,"areaStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"rgba(25,25,25,.3)","opacity":1,"shadowBlur":10,"shadowColor":"rgba(0,0,0,.5)"}}},"color":["#0CB906","#DF308C","#46C7EA","#0CB906","#f75d5f","#5967cc","#faa07b","#9ab7a8","#ea7ccc"],"legend":{"padding":0,"itemGap":10,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"orient":"horizontal","shadowBlur":0,"bottom":"auto","itemHeight":14,"show":true,"icon":"roundRect","itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"inherit","shadowOffsetY":0,"color":"inherit","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"transparent"},"right":"auto","top":"auto","borderRadius":0,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"inherit","shadowBlur":0,"width":"auto","type":"inherit","opacity":1,"shadowColor":"transparent"},"left":"right","borderWidth":0,"width":"80%","itemWidth":20,"textStyle":{"textBorderWidth":0,"color":"inherit","textShadowColor":"transparent","ellipsis":"...","overflow":"none","fontSize":12,"lineHeight":24,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":500,"textBorderColor":"transparent","textShadowBlur":0},"shadowColor":"rgba(0,0,0,.3)","height":"auto"},"series":{"animationDuration":6000,"symbol":"image://http://codegen.caihongy.cn/20250821/7b5e2c8bd30b4c81bf564c2fb5be1e44.png","areaStyle":{"color":"rgba(88,188,88,.2)"},"showSymbol":true,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"#58bd56","shadowBlur":0,"width":2,"type":"solid","opacity":1,"shadowColor":"#000"},"symbolSize":[20,21],"symbolOffset":[0,-9],"emphasis":{"lineStyle":{"color":"#000"}},"itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"#666","shadowOffsetY":0,"color":"inheirt","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"#000"},"animation":true},"tooltip":{"backgroundColor":"#123","textStyle":{"color":"#fff"}},"title":{"borderType":"solid","padding":0,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"shadowBlur":0,"bottom":"auto","show":true,"right":"auto","top":"auto","borderRadius":0,"left":"left","borderWidth":0,"textStyle":{"textBorderWidth":0,"color":"#333","textShadowColor":"transparent","fontSize":14,"lineHeight":24,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":600,"textBorderColor":"#666","textShadowBlur":0},"shadowColor":"transparent"}},
			bar: {"backgroundColor":"transparent","yAxis":{"axisLabel":{"borderType":"solid","rotate":0,"padding":0,"shadowOffsetX":0,"margin":12,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"color":"#333","shadowBlur":0,"show":true,"inside":false,"ellipsis":"...","overflow":"none","borderRadius":0,"borderWidth":0,"width":"","fontSize":12,"lineHeight":24,"shadowColor":"transparent","fontWeight":"normal","height":""},"axisTick":{"show":true,"length":5,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"inside":false},"splitLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#666","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":true},"minInterval":1,"axisLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":true},"splitArea":{"show":false,"areaStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"rgba(25,25,25,0.3)","opacity":1,"shadowBlur":10,"shadowColor":"rgba(0,0,0,.5)"}}},"xAxis":{"axisLabel":{"borderType":"solid","rotate":30,"padding":0,"shadowOffsetX":0,"margin":10,"backgroundColor":"transparent","borderColor":"#000","shadowOffsetY":0,"color":"#333","shadowBlur":0,"show":true,"inside":false,"ellipsis":"...","overflow":"truncate","borderRadius":0,"borderWidth":0,"width":120,"interval":0,"fontSize":12,"lineHeight":24,"shadowColor":"transparent","fontWeight":"normal","height":""},"axisTick":{"show":true,"length":5,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"inside":false},"splitLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":false},"minInterval":1,"axisLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"cap":"butt","color":"#333","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"rgba(0,0,0,.5)"},"show":true},"splitArea":{"show":false,"areaStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"rgba(25,25,25,.3)","opacity":1,"shadowBlur":10,"shadowColor":"rgba(0,0,0,.5)"}}},"color":["#0CB906","#DF308C","#46C7EA","#f75d5f","#5967cc","#faa07b","#9ab7a8","#ea7ccc"],"legend":{"padding":0,"itemGap":10,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"orient":"horizontal","shadowBlur":0,"bottom":"auto","itemHeight":14,"show":true,"icon":"roundRect","itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"inherit","shadowOffsetY":0,"color":"inherit","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"transparent"},"right":"auto","top":"auto","borderRadius":0,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"inherit","shadowBlur":0,"width":"auto","type":"inherit","opacity":1,"shadowColor":"transparent"},"left":"right","borderWidth":0,"width":"80%","itemWidth":20,"textStyle":{"textBorderWidth":0,"color":"inherit","textShadowColor":"transparent","ellipsis":"...","overflow":"none","fontSize":12,"lineHeight":12,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":500,"textBorderColor":"transparent","textShadowBlur":0},"shadowColor":"rgba(0,0,0,.3)","height":"auto"},"grid":{"x":"25%","y":"15%","y2":"15%","x2":"5%"},"series":{"barWidth":"12px","itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"#666","shadowOffsetY":0,"color":"","shadowBlur":0,"barBorderRadius":[10,0,0,0],"borderWidth":0,"opacity":1,"shadowColor":"#000"},"colorBy":"data","label":{"show":true,"position":"top"},"barCategoryGap":"20%"},"tooltip":{"backgroundColor":"#123","textStyle":{"color":"#fff"}},"title":{"borderType":"solid","padding":0,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"subtext":"","shadowBlur":0,"bottom":"auto","show":true,"right":"auto","subtextStyle":{"padding":[5,0,0,0],"borderColor":"red","color":"red","borderWidth":10},"top":"auto","borderRadius":0,"left":"left","borderWidth":0,"textStyle":{"textBorderWidth":0,"color":"#333","textShadowColor":"transparent","fontSize":14,"lineHeight":24,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":600,"textBorderColor":"#666","textShadowBlur":0},"shadowColor":"transparent"},"base":{"animate":false,"interval":2000}},
			pie: {"tooltip":{"backgroundColor":"#123","textStyle":{"color":"#fff"}},"backgroundColor":"transparent","color":["#4B72FB","#DF308C","#46C7EA","#0CB906","#f75d5f","#5967cc","#faa07b","#9ab7a8","#ea7ccc"],"title":{"borderType":"solid","padding":[5,0,0,0],"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"shadowBlur":0,"bottom":"auto","show":true,"right":"auto","top":"auto","borderRadius":0,"left":"left","borderWidth":0,"textStyle":{"textBorderWidth":0,"color":"#333","textShadowColor":"transparent","fontSize":14,"lineHeight":14,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":600,"textBorderColor":"#666","textShadowBlur":0},"shadowColor":"transparent"},"legend":{"padding":[5,0,0,0],"itemGap":10,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#666","shadowOffsetY":0,"orient":"horizontal","shadowBlur":0,"bottom":"auto","itemHeight":2,"show":true,"icon":"roundRect","itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"inherit","shadowOffsetY":0,"color":"inherit","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"transparent"},"right":0,"top":"auto","borderRadius":0,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"inherit","shadowBlur":0,"width":"auto","type":"inherit","opacity":1,"shadowColor":"transparent"},"left":"right","borderWidth":0,"width":"80%","itemWidth":2,"textStyle":{"textBorderWidth":0,"color":"inherit","textShadowColor":"transparent","ellipsis":"...","overflow":"none","fontSize":12,"lineHeight":12,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":500,"textBorderColor":"transparent","textShadowBlur":0},"shadowColor":"rgba(0,0,0,.3)","height":"auto"},"series":{"itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"#666","shadowOffsetY":0,"color":"","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"#000"},"label":{"borderType":"solid","rotate":0,"padding":0,"textBorderWidth":0,"backgroundColor":"transparent","borderColor":"#666","color":"inherit","show":true,"textShadowColor":"transparent","distanceToLabelLine":5,"ellipsis":"...","overflow":"none","borderRadius":0,"borderWidth":0,"fontSize":12,"lineHeight":18,"textShadowOffsetX":0,"position":"outside","textShadowOffsetY":0,"textBorderType":"solid","textBorderColor":"#666","textShadowBlur":0},"labelLine":{"show":true,"length":10,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"#666","shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"#000"},"length2":14,"smooth":false}}},
			funnel: {"tooltip":{"backgroundColor":"#123","textStyle":{"color":"#fff"}},"backgroundColor":"transparent","color":["#4B72FB","#DF308C","#46C7EA","#0CB906","#f75d5f","#5967cc","#faa07b","#9ab7a8","#ea7ccc"],"title":{"borderType":"solid","padding":2,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#ccc","shadowOffsetY":0,"shadowBlur":0,"bottom":"auto","show":true,"right":"auto","top":"auto","borderRadius":0,"left":"center","borderWidth":0,"textStyle":{"textBorderWidth":0,"color":"#666","textShadowColor":"transparent","fontSize":14,"lineHeight":12,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":500,"textBorderColor":"#ccc","textShadowBlur":0},"shadowColor":"transparent"},"legend":{"padding":5,"itemGap":10,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#ccc","shadowOffsetY":0,"orient":"vertical","shadowBlur":0,"bottom":"auto","itemHeight":2,"show":true,"icon":"roundRect","itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"inherit","shadowOffsetY":0,"color":"inherit","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"transparent"},"top":"auto","borderRadius":0,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"inherit","shadowBlur":0,"width":"auto","type":"inherit","opacity":1,"shadowColor":"transparent"},"left":"left","borderWidth":0,"width":"auto","itemWidth":2,"textStyle":{"textBorderWidth":0,"color":"inherit","textShadowColor":"transparent","ellipsis":"...","overflow":"none","fontSize":12,"lineHeight":20,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":500,"textBorderColor":"transparent","textShadowBlur":0},"shadowColor":"rgba(0,0,0,.3)","height":"auto"},"series":{"itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"#000","shadowOffsetY":0,"color":"","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"#000"},"label":{"borderType":"solid","rotate":0,"padding":0,"textBorderWidth":0,"backgroundColor":"transparent","borderColor":"#fff","color":"","show":true,"textShadowColor":"transparent","distanceToLabelLine":5,"ellipsis":"...","overflow":"none","borderRadius":0,"borderWidth":0,"fontSize":12,"lineHeight":18,"textShadowOffsetX":0,"position":"outside","textShadowOffsetY":0,"textBorderType":"solid","textBorderColor":"#fff","textShadowBlur":0},"labelLine":{"show":true,"length":10,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"shadowBlur":0,"width":1,"type":"solid","opacity":1,"shadowColor":"#000"},"length2":14,"smooth":false}}},
			boardBase: {"funnelNum":8,"lineNum":8,"radarNum":8,"gaugeNum":8,"barNum":8,"pieNum":8},
			gauge: {"tooltip":{"backgroundColor":"#123","textStyle":{"color":"#fff"}},"backgroundColor":"transparent","color":["#4B72FB","#DF308C","#46C7EA","#0CB906","#f75d5f","#5967cc","#faa07b","#9ab7a8","#ea7ccc"],"title":{"top":"top","left":"left","textStyle":{"fontSize":14,"lineHeight":24,"color":"#333","fontWeight":600}},"series":{"pointer":{"offsetCenter":[0,"10%"],"icon":"path://M2.9,0.7L2.9,0.7c1.4,0,2.6,1.2,2.6,2.6v115c0,1.4-1.2,2.6-2.6,2.6l0,0c-1.4,0-2.6-1.2-2.6-2.6V3.3C0.3,1.9,1.4,0.7,2.9,0.7z","width":8,"length":"80%"},"axisLine":{"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"opacity":0.5,"shadowBlur":1,"shadowColor":"#000"},"roundCap":true},"anchor":{"show":true,"itemStyle":{"color":"inherit"},"size":18,"showAbove":true},"emphasis":{"disabled":false},"progress":{"show":true,"roundCap":true,"overlap":true},"splitNumber":25,"detail":{"formatter":"{value}","backgroundColor":"inherit","color":"#fff","borderRadius":3,"width":20,"fontSize":12,"height":10},"title":{"fontSize":14},"animation":true}},
			radar: {"backgroundColor":"transparent","radar":{"shape":"circle"},"color":["#365E77","#DF308C","#0CB906","#7690cb","#49ada0","#5BBAEC","#a68a28","#EE142F","#FFE9E9"],"legend":{"padding":5,"itemGap":5,"shadowOffsetX":0,"backgroundColor":"transparent","borderColor":"#ccc","shadowOffsetY":0,"orient":"vertical","shadowBlur":0,"bottom":"auto","itemHeight":4,"show":true,"icon":"roundRect","itemStyle":{"borderType":"solid","shadowOffsetX":0,"borderColor":"inherit","shadowOffsetY":0,"color":"inherit","shadowBlur":0,"borderWidth":0,"opacity":1,"shadowColor":"transparent"},"right":"auto","top":"auto","borderRadius":0,"lineStyle":{"shadowOffsetX":0,"shadowOffsetY":0,"color":"inherit","shadowBlur":0,"width":"auto","type":"inherit","opacity":1,"shadowColor":"transparent"},"left":"right","borderWidth":0,"width":"auto","itemWidth":4,"textStyle":{"textBorderWidth":0,"color":"inherit","textShadowColor":"transparent","ellipsis":"...","overflow":"none","fontSize":12,"lineHeight":24,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":500,"textBorderColor":"transparent","textShadowBlur":0},"shadowColor":"rgba(0,0,0,.3)","height":"auto"},"series":{},"tooltip":{"backgroundColor":"#123","textStyle":{"color":"#7987FD"}},"title":{"top":"top","left":"left","textStyle":{"textBorderWidth":0,"color":"#365E77","textShadowColor":"transparent","fontSize":14,"lineHeight":14,"textShadowOffsetX":0,"textShadowOffsetY":0,"textBorderType":"solid","fontWeight":600,"textBorderColor":"#666","textShadowBlur":0}}},
			newsList: [],
			newsDetail: {},
			newsVisible: false,
			indexBgUrl: '',
			indexLogoUrl: '',
		};
	},
	mounted(){
		this.init();
		this.getordersCount();
		if(this.isAuth('orders','Main Page statistics',2)){
			this.ordersChat1();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.ordersChat2();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.ordersChat3();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.ordersChat4();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.getordersgoodnameOptions5()
			this.ordersChat5();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.getordersgoodnameOptions6()
			this.ordersChat6();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.getordersgoodnameOptions7()
			this.ordersChat7();
		}
		if(this.isAuth('orders','Main Page statistics',2)){
			this.getordersgoodnameOptions8()
			this.ordersChat8();
		}
		window.addEventListener('scroll', this.handleScroll)
		setTimeout(()=>{
			this.handleScroll()
		},100)
	},
	created() {
		this.$http.get('config/info?name=bIndexBackgroundImg',).then(rs=>{this.indexBgUrl = rs.data.data?rs.data.data.value:''})
		this.$http.get('config/info?name=bHomeLogo',).then(rs=>{this.indexLogoUrl = rs.data.data?rs.data.data.value:''})
	},
	computed: {
		sessionForm() {
			return JSON.parse(this.$storage.getObj('userForm'))
		},
		avatar(){
			return this.$storage.get('headportrait')?this.$storage.get('headportrait'):''
		},
	},
	methods:{
		handleScroll() {
			let arr = [
				{id:'home-title',css:'animate__'},
				{id:'statis1',css:'animate__'},
				{id:'news-box',css:'animate__'},
				{id:'calendar',css:'animate__'},
				{id:'ordersChart1',css:'animate__'},
				{id:'ordersChart2',css:'animate__'},
				{id:'ordersChart3',css:'animate__'},
				{id:'ordersChart4',css:'animate__'},
				{id:'ordersChart5',css:'animate__'},
				{id:'ordersChart6',css:'animate__'},
				{id:'ordersChart7',css:'animate__'},
				{id:'ordersChart8',css:'animate__'},
			]
			
			for (let i in arr) {
				let doc = document.getElementById(arr[i].id)
				if (doc) {
					let top = doc.offsetTop
					let win_top = window.innerHeight + window.pageYOffset
					// console.log(top,win_top)
					if (win_top > top && doc.classList.value.indexOf(arr[i].css) < 0) {
						// console.log(doc)
						doc.classList.add(arr[i].css)
					}
				}
			}
		},
		// 统计图动画
		myChartInterval(type, xAxisData, seriesData, myChart) {
			this.$nextTick(() => {
				setInterval(() => {
					let xAxis = xAxisData.shift()
					xAxisData.push(xAxis)
					let series = seriesData.shift()
					seriesData.push(series)
				
					if (type == 1) {
						myChart.setOption({
							xAxis: [{
								data: xAxisData
							}],
							series: [{
								data: seriesData
							}]
						});
					}
					if (type == 2) {
						myChart.setOption({
							yAxis: [{
								data: xAxisData
							}],
							series: [{
								data: seriesData
							}]
						});
					}
				}, $template2.back.board.bar.base.interval);
			})
		},
		changeStatQuery(arr) {
			if(arr.length==1) {
				if(arr[0] == 'users'&&this.$storage.get("sessionTable")=='users') {
					return true
				}
			}
			let role = this.$storage.get('role')
			for(let x in arr) {
				if(arr[x] == role) {
					return true
				}
			}
			return false
		},
		init(){
			if(this.$storage.get('Token')){
				this.$http({
					url: `${this.$storage.get('sessionTable')}/session`,
					method: "get"
				}).then(({ data }) => {
					if (data && data.code != 0) {
						router.push({ name: 'login' })
					}
				});
			}else{
				router.push({ name: 'login' })
			}
			this.$nextTick(() => {
				// --- 日历 ---
				this.year = this.now.getYear()
				this.month = this.now.getMonth()
				this.weeks = this.render(this.year, this.month);
			})
			this.getNewsList()
		},
		getNewsList(){
			let params = {
				page: 1,
				limit: 6,
				sort: 'addtime',
				order: 'desc',
			}
			this.$http({
				url: `news/list`,
				method: "get",
				params: params
			}).then(res => {
				if(res.data&&res.data.code==0){
					this.newsList = res.data.data.list
				}
			});
		},
		newsDetailClick(row){
			this.newsDetail = row
			this.newsVisible = true
		},
		// 日历
		nyear() {
			this.year = this.year + 1
			this.weeks = this.render(this.year, this.month)
		},
		pyear() {
			this.year = this.year - 1
			this.weeks = this.render(this.year, this.month)
		},
		nmonth() {
			this.month = this.month + 1
			if (this.month > 12) {
				this.month = 1
				this.year = this.year + 1
			}
			this.weeks = this.render(this.year, this.month)
		},
		pmonth() {
			this.month = this.month - 1
			if (this.month < 1) {
				this.month = 12
				this.year = this.year - 1
			}
			this.weeks = this.render(this.year, this.month)
		},
		// 日历
		render(year, month, weekStart = 1) {
			let months = SolarMonth.fromYm(year, month)
			let weeks = []
		
			months.getWeeks(weekStart).forEach(w => {
				let week = {
					index: 0,
					days: []
				}
				week.index = w.getIndexInYear()
				let days = []
				w.getDays().forEach(d => {
					days.push(this.buildDay(d, month))
				})
				week.days = days
				weeks.push(week)
			})
			return weeks
		},
		buildDay(d, month) {
			let lunar = d.getLunar()
			let day = {
				day: 0,
				text: '',
				isFestival: false,
				isToday: false,
				isOther: false,
				isHoliday: false,
				isRest: false
			}
			day.day = d.getDay()
			let text = lunar.getDayInChinese()
			if (1 === d.getDay()) {
				text = lunar.getMonthInChinese() + '月'
			}
			// let otherFestivals = d.getOtherFestivals()
			// if (otherFestivals.length > 0) {
			// 	text = otherFestivals[0]
			// 	day.isFestival = true
			// }
			// otherFestivals = lunar.getOtherFestivals()
			// if (otherFestivals.length > 0) {
			// 	text = otherFestivals[0]
			// 	day.isFestival = true
			// }
			let festivals = d.getFestivals()
			if (festivals.length > 0) {
				text = festivals[0]
				day.isFestival = true
			}
			festivals = lunar.getFestivals()
			if (festivals.length > 0) {
				text = festivals[0]
				day.isFestival = true
			}
			let jq = lunar.getJieQi()
			if (jq) {
				text = jq
				day.isFestival = true
			}
			day.text = text
			if (d.toYmd() === this.now.toYmd()) {
				day.isToday = true
			}
			if (d.getMonth() !== month) {
				day.isOther = true
			}
			let h = HolidayUtil.getHoliday(d.getYear(), d.getMonth(), d.getDay())
			if (h) {
				day.isHoliday = true
				day.isRest = !h.isWork()
			}
			return day
		},
		// 日历
		getordersCount() {
			this.$http({
				url: `orders/count`,
				method: "get"
			}).then(({
				data
			}) => {
				if (data && data.code == 0) {
					this.ordersCount = data.data
				}
			})
		},
		ordersChat1(e=null) {
			this.$nextTick(()=>{
				var ordersChart1 = echarts.init(document.getElementById("ordersChart1"),'macarons');
				let params = {}
				this.$http({
					url: `orders/value/goodname/buynumber`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.barNum){
								break;
							}
							xAxis.push(res[i].goodname);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].goodname
							})
						}
						var option = {};
						let titleObj = this.bar.title
						titleObj.text = 'Product sales volume'
						
						const legendObj = this.bar.legend
						let tooltipObj = {trigger: 'item',formatter: '{b} : {c}'}
						tooltipObj = Object.assign(tooltipObj , this.bar.tooltip?this.bar.tooltip:{})
				
						let xAxisObj = this.bar.xAxis
						xAxisObj.type = 'category'
						xAxisObj.data = xAxis
						
						let yAxisObj = this.bar.yAxis
						yAxisObj.type = 'value'
						let seriesObj = {
							data: yAxis,
							type: 'bar',
						}
						seriesObj = Object.assign(seriesObj , this.bar.series)
						const gridObj = this.bar.grid
						
						option = {
							backgroundColor: this.bar.backgroundColor,
							color: this.bar.color,
							title: titleObj,
							legend: legendObj,
							grid: gridObj,
							tooltip: tooltipObj,
							xAxis: xAxisObj,
							yAxis: yAxisObj,
							series: [seriesObj]
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart1.setOption(option);
				
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart1.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},

		ordersChat2(e=null) {
			this.$nextTick(()=>{

				var ordersChart2 = echarts.init(document.getElementById("ordersChart2"),'macarons');
				let params = {}
				this.$http({
					url: `orders/value/goodname/total`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.funnelNum){
								break;
							}
							xAxis.push(res[i].goodname);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].goodname
							})
						}
						var option = {};
						let titleObj = this.funnel.title
						titleObj.text = 'Sales revenue of goods'
						
						let legendObj = {
							data: xAxis,
						}
						legendObj = Object.assign(legendObj , this.funnel.legend)
						let tooltipObj = {trigger: 'item',formatter: '{b} : {c}'}
						tooltipObj = Object.assign(tooltipObj , this.funnel.tooltip?this.funnel.tooltip:{})
						let seriesObj = {
							name: 'Sales revenue of goods',
							data: pArray,
							type: 'funnel',
							left: '10%',
							top: 60,
							bottom: 60,
							width: '80%',
							minSize: '0%',
							maxSize: '100%',
						}
						seriesObj = Object.assign(seriesObj , this.funnel.series)
						const gridObj = this.funnel.grid
						option = {
							backgroundColor: this.funnel.backgroundColor,
							color: this.funnel.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							series: seriesObj,
							grid: gridObj
						}
						// 使用刚指定的配置项和数据显示图表。
						ordersChart2.setOption(option);
				
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart2.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},

		ordersChat3(e=null) {
			this.$nextTick(()=>{

				var ordersChart3 = echarts.init(document.getElementById("ordersChart3"),'macarons');
				let params = {}
				this.$http({
					url: `orders/value/goodtype/buynumber`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.pieNum){
								break;
							}
							xAxis.push(res[i].goodtype);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].goodtype
							})
						}
						var option = {};
						let titleObj = this.pie.title
						titleObj.text = 'Sales volume of commodity categories'
						
						const legendObj = this.pie.legend
						let tooltipObj = {trigger: 'item',formatter: '{b} : {c} ({d}%)'}
						tooltipObj = Object.assign(tooltipObj , this.pie.tooltip?this.pie.tooltip:{})
						
						let seriesObj = {
							type: 'pie',
							radius: ['25%', '55%'],
							center: ['50%', '60%'],
							data: pArray,
							emphasis: {
								itemStyle: {
									shadowBlur: 10,
									shadowOffsetX: 0,
									shadowColor: 'rgba(0, 0, 0, 0.5)'
								}
							}
						}
						seriesObj = Object.assign(seriesObj , this.pie.series)
						const gridObj = this.pie.grid
						
						option = {
							backgroundColor: this.pie.backgroundColor,
							color: this.pie.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							series: [seriesObj],
							grid: gridObj
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart3.setOption(option);
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart3.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},
		ordersChat4(e=null) {
			this.$nextTick(()=>{

				var ordersChart4 = echarts.init(document.getElementById("ordersChart4"),'macarons');
				let params = {}
				this.$http({
					url: `orders/value/goodtype/total`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.pieNum){
								break;
							}
							xAxis.push(res[i].goodtype);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].goodtype
							})
						}
						var option = {};
						let titleObj = this.pie.title
						titleObj.text = 'Sales of goods category'
						
						const legendObj = this.pie.legend
						let tooltipObj = {trigger: 'item',formatter: '{b} : {c} ({d}%)'}
						tooltipObj = Object.assign(tooltipObj , this.pie.tooltip?this.pie.tooltip:{})
						
						let seriesObj = {
							type: 'pie',
							radius: ['25%', '55%'],
							roseType: 'area',
							center: ['50%', '60%'],
							data: pArray,
							emphasis: {
								itemStyle: {
									shadowBlur: 10,
									shadowOffsetX: 0,
									shadowColor: 'rgba(0, 0, 0, 0.5)'
								}
							}
						}
						seriesObj = Object.assign(seriesObj , this.pie.series)
						const gridObj = this.pie.grid
						option = {
							backgroundColor: this.pie.backgroundColor,
							color: this.pie.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							series: [seriesObj],
							grid: gridObj
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart4.setOption(option);

						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart4.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},
		getordersgoodnameOptions5() {
			this.$http.get('option/orders/goodname',
			).then(rs=>{
				this.ordersChartOptions5 = rs.data.data
			})
		},
		ordersChat5(e=null) {
			if(this.changeStatQuery(['users'])) {
				document.getElementById('ordersChart5').setAttribute('style','width: 100%;height: calc(100% - 50px)')
			}
			this.$nextTick(()=>{

				var ordersChart5 = echarts.init(document.getElementById("ordersChart5"),'macarons');
				let params = {}
				if(this.orderschartQuery5.goodname) {
					params.conditionColumn = 'goodname'
					params.conditionValue = this.orderschartQuery5.goodname
				}
				this.$http({
					url: `orders/value/addtime/total/日`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.lineNum){
								break;
							}
							xAxis.push(res[i].addtime);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].addtime
							})
						}
						var option = {};
						let titleObj = this.line.title
						titleObj.text = 'Daily sales volume'
						
						const legendObj = this.line.legend
						let tooltipObj = { trigger: 'item',formatter: '{b} : {c}'}
						tooltipObj = Object.assign(tooltipObj , this.line.tooltip?this.line.tooltip:{})
						
						let xAxisObj = this.line.xAxis
						xAxisObj.type = 'category'
						xAxisObj.data = xAxis
						
						let yAxisObj = this.line.yAxis
						yAxisObj.type = 'value'
						
						let seriesObj = {
							data: yAxis,
							type: 'line',
							smooth: true
						}
						seriesObj = Object.assign(seriesObj , this.line.series)
						const gridObj = this.line.grid
						option = {
							backgroundColor: this.line.backgroundColor,
							color: this.line.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							xAxis: xAxisObj,
							yAxis: yAxisObj,
							series: [seriesObj],
							grid: gridObj
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart5.setOption(option);
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart5.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},
		getordersgoodnameOptions6() {
			this.$http.get('option/orders/goodname',
			).then(rs=>{
				this.ordersChartOptions6 = rs.data.data
			})
		},
		ordersChat6(e=null) {
			if(this.changeStatQuery(['users'])) {
				document.getElementById('ordersChart6').setAttribute('style','width: 100%;height: calc(100% - 50px)')
			}
			this.$nextTick(()=>{

				var ordersChart6 = echarts.init(document.getElementById("ordersChart6"),'macarons');
				let params = {}
				if(this.orderschartQuery6.goodname) {
					params.conditionColumn = 'goodname'
					params.conditionValue = this.orderschartQuery6.goodname
				}
				this.$http({
					url: `orders/value/addtime/total/月`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.barNum){
								break;
							}
							xAxis.push(res[i].addtime);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].addtime
							})
						}
						var option = {};
						let titleObj = this.bar.title
						titleObj.text = 'monthly sales volume'
						
						const legendObj = this.bar.legend
						
						let tooltipObj = {trigger: 'item',formatter: '{b} : {c}'}
						tooltipObj = Object.assign(tooltipObj , this.bar.tooltip?this.bar.tooltip:{})
						let xAxisObj = this.bar.xAxis
						xAxisObj.type = 'category'
						xAxisObj.data = xAxis
						
						let yAxisObj = this.bar.yAxis
						yAxisObj.type = 'value'
				
						let seriesObj = {
							data: yAxis,
							type: 'bar',
						}
						seriesObj = Object.assign(seriesObj , this.bar.series)
						const gridObj = this.bar.grid
						option = {
							backgroundColor: this.bar.backgroundColor,
							color: this.bar.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							xAxis: xAxisObj,
							yAxis: yAxisObj,
							series: [seriesObj],
							grid: gridObj
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart6.setOption(option);
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart6.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},
		getordersgoodnameOptions7() {
			this.$http.get('option/orders/goodname',
			).then(rs=>{
				this.ordersChartOptions7 = rs.data.data
			})
		},
		ordersChat7(e=null) {
			if(this.changeStatQuery(['users'])) {
				document.getElementById('ordersChart7').setAttribute('style','width: 100%;height: calc(100% - 50px)')
			}
			this.$nextTick(()=>{

				var ordersChart7 = echarts.init(document.getElementById("ordersChart7"),'macarons');
				let params = {}
				if(this.orderschartQuery7.goodname) {
					params.conditionColumn = 'goodname'
					params.conditionValue = this.orderschartQuery7.goodname
				}
				this.$http({
					url: `orders/value/addtime/total/季`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.lineNum){
								break;
							}
							xAxis.push(res[i].addtime);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].addtime
							})
						}
						var option = {};
						let titleObj = this.line.title
						titleObj.text = 'Quarterly sales volume'
						
						const legendObj = this.line.legend
						let tooltipObj = { trigger: 'item',formatter: '{b} : {c}'}
						tooltipObj = Object.assign(tooltipObj , this.line.tooltip?this.line.tooltip:{})
						
						let xAxisObj = this.line.xAxis
						xAxisObj.type = 'category'
						xAxisObj.data = xAxis
						
						let yAxisObj = this.line.yAxis
						yAxisObj.type = 'value'
						
						let seriesObj = {
							data: yAxis,
							type: 'line',
							areaStyle: {}
						}
						seriesObj = Object.assign(seriesObj , this.line.series)
						const gridObj = this.line.grid
						option = {
							backgroundColor: this.line.backgroundColor,
							color: this.line.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							xAxis: xAxisObj,
							yAxis: yAxisObj,
							series: [seriesObj],
							grid: gridObj
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart7.setOption(option);
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart7.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},
		getordersgoodnameOptions8() {
			this.$http.get('option/orders/goodname',
			).then(rs=>{
				this.ordersChartOptions8 = rs.data.data
			})
		},
		ordersChat8(e=null) {
			if(this.changeStatQuery(['users'])) {
				document.getElementById('ordersChart8').setAttribute('style','width: 100%;height: calc(100% - 50px)')
			}
			this.$nextTick(()=>{

				var ordersChart8 = echarts.init(document.getElementById("ordersChart8"),'macarons');
				let params = {}
				if(this.orderschartQuery8.goodname) {
					params.conditionColumn = 'goodname'
					params.conditionValue = this.orderschartQuery8.goodname
				}
				this.$http({
					url: `orders/value/addtime/total/年`,
					method: "get",
					params
				}).then(({ data }) => {
					if (data && data.code === 0) {
						let res = data.data;
						let xAxis = [];
						let yAxis = [];
						let pArray = []
						for(let i=0;i<res.length;i++){
							if(this.boardBase&&i==this.boardBase.barNum){
								break;
							}
							xAxis.push(res[i].addtime);
							yAxis.push(parseFloat((res[i].total)));
							pArray.push({
								value: parseFloat((res[i].total)),
								name: res[i].addtime
							})
						}
						var option = {};
						let titleObj = this.bar.title
						titleObj.text = 'annual sales'
						
						const legendObj = this.bar.legend
						
						let tooltipObj = {trigger: 'item',formatter: '{b} : {c}'}
						tooltipObj = Object.assign(tooltipObj , this.bar.tooltip?this.bar.tooltip:{})
						let xAxisObj = this.bar.xAxis
						xAxisObj.type = 'value'
						
						let yAxisObj = this.bar.yAxis
						yAxisObj.type = 'category'
						yAxisObj.data = xAxis
				
						let seriesObj = {
							data: yAxis,
							type: 'bar',
						}
						seriesObj = Object.assign(seriesObj , this.bar.series)
						const gridObj = this.bar.grid
						option = {
							backgroundColor: this.bar.backgroundColor,
							color: this.bar.color,
							title: titleObj,
							legend: legendObj,
							tooltip: tooltipObj,
							xAxis: xAxisObj,
							yAxis: yAxisObj,
							series: [seriesObj],
							grid: gridObj
						};
						// 使用刚指定的配置项和数据显示图表。
						ordersChart8.setOption(option);
						//根据窗口的大小变动图表
						window.onresize = function() {
							ordersChart8.resize();
						};
					}else{
						this.$message({
							message: data.msg,
							type: "warning",
							duration: 1500,
						})
					}
				});
			})
		},
	}
};
</script>
<style lang="scss" scoped>
	.home-content {
		padding: 0 20px 20px;
		background: url(http://codegen.caihongy.cn/20250831/2f01add4dd894260a0488beedfd4183a.png) no-repeat center top / cover;
		display: flex;
		width: 100%;
		min-height: 100vh;
		flex-wrap: wrap;
		.home-title {
			padding: 0;
			box-shadow: none;
			margin: 10px 0;
			display: flex;
			width: 100%;
			justify-content: center;
			align-items: center;
			transition: 0.3s;
			.titles {
				padding: 0;
				color: #666;
				font-weight: 500;
				font-size: 30px;
				line-height: 44px;
				span {
				}
			}
		}
		.home-title:hover {
			transform: translate3d(0, 0px, 0);
		}
		.statis-box {
			margin: 0px 0 20px -10px;
			background: none;
			display: flex;
			width: calc(100% + 20px);
			justify-content: center;
			align-items: center;
			flex-wrap: wrap;
			.statis1 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/c11d54f1108045c4b3026a2b587e26a1.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 40px;
					justify-content: center;
					align-items: center;
					height: 40px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis1:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
			}
			.statis2 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/0d6f8a68cf124d038ea25aea4df9bbfe.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis2:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
			}
			.statis3 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/2b82eeabe4834631b5ef8911a4e97dae.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis3:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
			}
			.statis4 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/5766bbf5ab7f46189c1815b491f306d2.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis4:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
			}
			.statis5 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/c11d54f1108045c4b3026a2b587e26a1.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis5:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
				background: rgba(255,255,255,1);
			}
			.statis6 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/0d6f8a68cf124d038ea25aea4df9bbfe.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis6:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
				background: rgba(255,255,255,1);
			}
			.statis7 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/2b82eeabe4834631b5ef8911a4e97dae.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis7:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
				background: rgba(255,255,255,1);
			}
			.statis8 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/5766bbf5ab7f46189c1815b491f306d2.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis8:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
				background: rgba(255,255,255,1);
			}
			.statis9 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/c11d54f1108045c4b3026a2b587e26a1.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis9:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
				background: rgba(255,255,255,1);
			}
			.statis10 {
				border-radius: 0px;
				box-shadow: none;
				padding: 20px 20px 20px 100px;
				margin: 10px;
				background: url(http://codegen.caihongy.cn/20250826/0d6f8a68cf124d038ea25aea4df9bbfe.png) no-repeat center center / 100% 100%;
				display: flex;
				width: calc(20% - 20px);
				transition: 0.3s;
				height: 130px;
				.left {
					background: none;
					display: none;
					width: 48px;
					justify-content: center;
					align-items: center;
					height: 48px;
					order: 2;
					.iconfont {
						border-radius: 0;
						padding: 0;
						color: #00c7f2;
						background: #eaf3fa;
						font-weight: 500;
						width: 48px;
						font-size: 32px;
						line-height: 40px;
						text-align: center;
						height: 40px;
					}
				}
				.right {
					flex-direction: column;
					display: flex;
					width: 100%;
					justify-content: space-between;
					.num {
						margin: 5px 0;
						color: #FFFFFF;
						font-weight: 600;
						font-size: 30px;
						order: 2;
					}
					.name {
						margin: 5px 0;
						color: #FFFFFF;
						font-size: 16px;
						line-height: 24px;
						height: 24px;
					}
				}
			}
			.statis10:hover {
				box-shadow: 0 3px 0px rgba(0,0,0,.1);
				transform: translate3d(0, -6px, 0);
				z-index: 1;
				background: rgba(255,255,255,1);
			}
		}
		.news-box {
			border: 1px solid #707070;
			padding: 20px 20px;
			margin:  0;
			display: flex;
			transition: 0.3s;
			border-radius: 0px;
			box-shadow: none;
			flex-direction: column;
			flex: 1;
			background: #fff;
			width: 50%;
			justify-content: center;
			align-items: center;
			.news-title {
				color: #333333;
				font-weight: 600;
				width: 100%;
				font-size: 18px;
				line-height: 1;
			}
			.news-list {
				display: flex;
				width: 100%;
				justify-content: space-between;
				align-items: center;
				flex-wrap: wrap;
			}
			.news-item {
				cursor: pointer;
				padding: 10px 0 5px 0px;
				margin: 10px 0 0 0;
				display: flex;
				width: calc(100% - 0px);
				border-color: #DBDBDB;
				border-width: 0 0 1px 0;
				justify-content: space-between;
				align-items: center;
				border-style: solid;
				.news-text {
					padding: 0 0 0 5px;
					color: #333333;
					white-space: nowrap;
					font-weight: 500;
					font-size: 16px;
					border-color: #0CB906;
					line-height: 2;
					text-overflow: ellipsis;
					overflow: hidden;
					flex: 1;
					width: 100%;
					border-width: 0 0 0 3px;
					border-style: solid;
				}
				.news-img-box {
					margin: 0 10px 0 0;
					overflow: hidden;
					display: none;
					width: auto;
					height: auto;
					img {
						object-fit: cover;
						width: 60px;
						height: 60px;
					}
				}
				.news-desc {
					overflow: hidden;
					color: #666;
					white-space: nowrap;
					flex: 1;
					display: none;
					width: 100%;
					text-overflow: ellipsis;
				}
				.news-time {
					padding: 5px 30px 0 30px;
					color: #999999;
					background: url(http://codegen.caihongy.cn/20250825/2323d76a46fe4781a3ddee217e3e5363.png)  no-repeat  left center / 34px 34px;
					font-size: 13px;
				}
			}
		}
		.news-box:hover {
			box-shadow: 0 3px 0px rgba(0,0,0,.1);
			transform: translate3d(0, 0px, 0);
			z-index: 1;
			background: rgba(255,255,255,1);
		}
		.calendar {
			border: 1px solid #707070;
			padding: 0px;
			margin:  0;
			display: flex;
			transition: 0.3s;
			border-radius: 0px;
			box-shadow: none;
			flex-direction: column;
			flex: 1.06;
			background: #fff;
			width: 50%;
			justify-content: center;
			align-items: center;
			.option {
				border-radius: 0px 0px 0 0;
				padding: 10px;
				color: #000;
				background: #fff;
				display: flex;
				width: 100%;
				font-size: 16px;
				justify-content: space-between;
				flex-wrap: wrap;
				height: auto;
				.pyear {
					cursor: pointer;
					border-radius: 4px;
					padding: 0 12px;
					color: inherit;
					background: none;
					display: none;
					width: auto;
					font-size: inherit;
					justify-content: center;
					align-items: center;
					height: 40px;
					.iconfont {
						margin: 0 2px;
						color: inherit;
						font-size: inherit;
					}
				}
				.pyear:hover {
					opacity: 0.8;
				}
				.pmonth {
					cursor: pointer;
					border-radius: 4px;
					padding: 0 12px;
					color: inherit;
					background: none;
					display: flex;
					width: auto;
					font-size: inherit;
					justify-content: center;
					align-items: center;
					height: 40px;
					.iconfont {
						margin: 0 2px;
						color: inherit;
						display: none;
						font-size: inherit;
					}
				}
				.pmonth:hover {
					opacity: 0.8;
				}
				.date-box {
					padding: 0 10px;
					display: flex;
					justify-content: center;
					align-items: center;
					order: -1;
					.year {
						margin: 0 2px;
						color: inherit;
						font-size: 20px;
					}
					.month {
						margin: 0 2px;
						color: inherit;
						font-size: 20px;
					}
				}
				.nmonth {
					cursor: pointer;
					border-radius: 4px;
					padding: 0 12px;
					color: inherit;
					background: none;
					display: flex;
					width: auto;
					font-size: inherit;
					justify-content: center;
					align-items: center;
					height: 40px;
					.iconfont {
						margin: 0 2px;
						color: inherit;
						display: none;
						font-size: inherit;
					}
				}
				.nmonth:hover {
					opacity: 0.8;
				}
				.nyear {
					cursor: pointer;
					border-radius: 4px;
					padding: 0 12px;
					color: inherit;
					background: none;
					display: none;
					width: auto;
					font-size: inherit;
					justify-content: center;
					align-items: center;
					height: 40px;
					.iconfont {
						margin: 0 2px;
						color: inherit;
						font-size: inherit;
					}
				}
				.nyear:hover {
					opacity: 0.8;
				}
			}
			table {
				border-radius: 0 0 0px 0px;
				padding: 0 0 10px;
				background: #fff;
				width: 100%;
				height: auto;
				thead {
					width: 100%;
					height: auto;
					tr {
						display: flex;
						width: 100%;
						justify-content: center;
						align-items: center;
						height: auto;
						th {
							color: #666;
							flex: 1;
							display: flex;
							font-size: 16px;
							line-height: 30px;
							justify-content: center;
							align-items: center;
						}
					}
				}
				tbody {
					width: 100%;
					height: auto;
					tr {
						display: flex;
						width: 100%;
						justify-content: center;
						align-items: center;
						height: auto;
						td {
							cursor: pointer;
							padding: 2px 10px;
							flex: 1;
							display: flex;
							height: auto;
							.text {
								border-radius: 0px;
								flex-direction: column;
								background: #fff;
								display: flex;
								width: 100%;
								justify-content: center;
								align-items: center;
								height: 100%;
							}
							.text:hover {
								background: #f4f7fe;
							}
							.text .new {
								color: #000;
								font-size: 18px;
								line-height: 1.4;
							}
							.text .old {
								color: #666;
								font-size: 14px;
								line-height: 1.4;
							}
						}
						td.festival {
							.text {
								border-radius: 24px;
								flex-direction: column;
								background: rgba(12, 185, 6, 0.5);
								display: flex;
								width: 100%;
								justify-content: center;
								align-items: center;
								height: 100%;
							}
							.text:hover {
								background: rgba(12, 185, 6, 0.5);
							}
							.text .new {
								color: #000;
								font-size: 18px;
								line-height: 1.4;
							}
							.text .old {
								color: #666;
								font-size: 14px;
								line-height: 1.4;
							}
						}
						td.other {
							.text {
								border-radius: 0px;
								flex-direction: column;
								background: #fff;
								display: flex;
								width: 100%;
								justify-content: center;
								align-items: center;
								opacity: 0.3;
								height: 100%;
							}
							.text:hover {
								background: rgba(12, 185, 6, 0.5);
							}
							.text .new {
								color: #000;
								font-size: 18px;
								line-height: 1.4;
							}
							.text .old {
								color: #666;
								font-size: 14px;
								line-height: 1.4;
							}
						}
						td.today {
							.text {
								border-radius: 24px;
								flex-direction: column;
								color: #fff;
								background: #0CB906;
								display: flex;
								width: 100%;
								justify-content: center;
								align-items: center;
								height: 100%;
							}
							.text:hover {
								background: #0CB906;
								opacity: 0.8;
							}
							.text .new {
								color: inherit;
								font-size: 18px;
								line-height: 1.4;
							}
							.text .old {
								color: inherit;
								font-size: 14px;
								line-height: 1.4;
							}
						}
					}
				}
			}
		}
		.calendar:hover {
			box-shadow: 0 3px 0px rgba(0,0,0,.1);
			transform: translate3d(0, 0px, 0);
			z-index: 1;
			background: rgba(255,255,255,1);
		}
		// echarts8
		.type8 {
			padding: 0;
			align-content: flex-start;
			background: none;
			display: flex;
			width: 100%;
			justify-content: space-between;
			flex-wrap: wrap;
			height: auto;
			.echarts1 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 10px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 1px 0px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts1:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 10px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 1px 0px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts2 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 10px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts2:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 10px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts3 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0px 0px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts3:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0px 0px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts4 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts4:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts5 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0px 0px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts5:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0px 0px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts6 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts6:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 50%;
				border-color: #707070;
				border-width: 0 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts7 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 100%;
				border-color: #707070;
				border-width: 0px 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts7:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 100%;
				border-color: #707070;
				border-width: 0px 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts8 {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 100%;
				border-color: #707070;
				border-width: 0px 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
			.echarts8:hover {
				border-radius: 0px;
				padding: 20px;
				box-shadow: none;
				margin: 0px 0 0 0;
				background: rgba(255,255,255,1);
				width: 100%;
				border-color: #707070;
				border-width: 0px 1px 1px 1px;
				border-style: solid;
				transition: 0.3s;
				height: 400px;
			}
		}
	}
	
	.echarts-flag-2 {
		display: flex;
		flex-wrap: wrap;
		justify-content: space-between;
		padding: 10px 20px;
		background: rebeccapurple;
	
		&>div {
			width: 32%;
			height: 300px;
			margin: 10px 0;
			background: rgba(255,255,255,.1);
			border-radius: 8px;
			padding: 10px 20px;
		}
	}
	.animate__animated {
		animation-fill-mode: none;
	}
</style>
