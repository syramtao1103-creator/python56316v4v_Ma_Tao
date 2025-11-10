<template>
	<div class="home-preview">

		<!-- Search -->
		<div id="search" class="search animate__animated">
			<div class="select">
				<el-select v-model="queryIndex">
					<el-option
						v-for="(item,index) in queryList"
						:key="index"
						:label="item.queryName"
						:value="index"
					></el-option>
				</el-select>
			</div>
			<div class="input" v-if="queryIndex==0">
				<el-input v-model="remaishangpinshangpinmingcheng" placeholder="Product Name"></el-input>
			</div>
			<div class="btn" v-if="queryIndex==0">
				<el-button class="search_btn" type="primary" @click="search('remaishangpin')">
					<span class="icon iconfont icon-fangdajing07"></span>
					Search
				</el-button>
			</div>
		</div>
		<!-- Search -->



		<!-- 新闻资讯 -->
		<div id="animate_newsnews" class="news animate__animated">
			<div class="news_title_box">
				<span class="news_title">Announcement and Information</span>
				<span class="news_subhead">{{'news'.toUpperCase()}}</span>
			</div>
			<!-- 样式九 -->
			<div v-if="newsList.length" class="list list9 index-pv1">
				<div v-for="(item,index) in newsList" v-if="index<6" :key="index" @click="toDetail('newsDetail', item)" class="list-item animation-box">
					<div class="Name line1">{{ item.title }}</div>
					<div class="desc line2">{{ item.introduction }}</div>
					<div class="time_item">
						<span class="icon iconfont icon-shijian21"></span>
						<span class="label">Release Time：</span>
						<span class="text">{{item.addtime.split(' ')[0]}}</span>
					</div>
					<div class="publisher_item">
						<span class="icon iconfont icon-geren16"></span>
						<span class="label">publisher：</span>
						<span class="text">{{item.Name}}</span>
					</div>
					<div class="collect_item">
						<span class="icon iconfont icon-shoucang10"></span>
						<span class="label">Number of collections：</span>
						<span class="text">{{item.storeupnum}}</span>
					</div>
					<div class="new9-list-item-identification">view details →</div>
				</div>
			</div>
			<div class="moreBtn" @click="moreBtn('news')">
				<span class="text">See More</span>
				<i class="icon iconfont "></i>
			</div>
		</div>
		<!-- 新闻资讯 -->
		<!-- Product Recommendation -->
		<div id="animate_recommendremaishangpin" class="recommend animate__animated">
			<div class="recommend_title_box">
				<span class="recommend_title">Hot Product Recommend</span>
				<span class="recommend_subhead">{{'remaishangpin'.toUpperCase()}} RECOMMEND</span>
			</div>
			<!-- 样式三 -->
			<div class="list list3 index-pv1">
				<div class="swiper-container" id="recommendremaishangpin">
					<div class="swiper-wrapper">
						<div class="swiper-slide animation-box" v-for="(item,index) in remaishangpinRecommend" :key="index" @click="toDetail('remaishangpinDetail', item)">
							<img :Name="item.id" v-if="preHttp(item.shangpintupian)" :src="item.shangpintupian.split(',')[0]" alt="" />
							<img :Name="item.id" v-else :src="baseUrl + (item.shangpintupian?item.shangpintupian.split(',')[0]:'')" alt="" />
							<div class="Name line1">{{item.shangpinmingcheng}}</div>
							<div class="Name line1">Brand:{{item.pinpai}}</div>
							<div class="price">￥{{item.price}}</div>
							<div class="time_item">
								<span class="icon iconfont icon-shijian21"></span>
								<span class="label">Release Time：</span>
								<span class="text">{{item.addtime.split(' ')[0]}}</span>
							</div>
							<div class="like_item">
								<span class="icon iconfont icon-zan10"></span>
								<span class="label">Number of likes：</span>
								<span class="text">{{item.thumbsupnum}}</span>
							</div>
							<div class="collect_item">
								<span class="icon iconfont icon-shoucang10"></span>
								<span class="label">Number of collections：</span>
								<span class="text">{{item.storeupnum}}</span>
							</div>
							<div class="view_item">
								<span class="icon iconfont icon-chakan2"></span>
								<span class="label">Hits：</span>
								<span class="text">{{item.clicknum}}</span>
							</div>
						</div>
					</div>
					<!-- 如果需要导航按钮 -->
					<div class="swiper-button-prev"></div>
					<div class="swiper-button-next"></div>
				</div>
			</div>
			<div class="moreBtn" @click="moreBtn('remaishangpin')">
				<span class="text">See More</span>
				<i class="icon iconfont "></i>
			</div>
		</div>
		<!-- Product Recommendation -->
	</div>
</template>

<script>
import 'animate.css'
import Swiper from "swiper";

	export default {
		//数据集合
		data() {
			return {
				baseUrl: '',
				queryList:[
					{
						queryName:"Product Name",
					},
				],
				queryIndex: 0,
				remaishangpinshangpinmingcheng: '',
				newsList: [],
				remaishangpinRecommend: [],





			}
		},
		created() {
			this.baseUrl = this.$config.baseUrl;
			this.getNewsList();
			this.getList();
		},
		mounted() {
			window.addEventListener('scroll', this.handleScroll)
			setTimeout(()=>{
				this.handleScroll()
			},100)
			
			this.swiperChanges()
		},
		beforeDestroy() {
			window.removeEventListener('scroll', this.handleScroll)
		},
		computed: {
			userName() {
				return localStorage.getItem('userName')
			}
		},
		//方法集合
		methods: {
			swiperChanges() {
				setTimeout(()=>{
				},750)
			},

			listIndexClick12(index, Name) {
				this['listIndex12' + Name] = index
				this.getList()
				
				document.querySelectorAll('.lists .list12' + Name + ' .list .item').forEach(el => {
				  el.classList.remove("active")
				})
				setTimeout(() => {
				  document.querySelectorAll('.lists .list12' + Name + ' .list .item').forEach(el => {
					el.classList.add("active")
				  })
				}, 1);
			},

			handleScroll() {
				let arr = [
					{id:'search',css:'animate__'},
					{id:'about',css:'animate__'},
					{id:'system',css:'animate__'},
					{id:'animate_recommendremaishangpin',css:'animate__'},
					{id:'animate_newsnews',css:'animate__'},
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
			preHttp(str) {
				return str && str.substr(0,4)=='http';
			},
			preHttp2(str) {
				return str && str.split(',w').length>1;
			},
			search(tableName) {
				if (this.queryIndex == 0 && this.remaishangpinshangpinmingcheng) {
					this.$router.push({path: '/index/' + tableName, query: {indexQueryCondition: this.remaishangpinshangpinmingcheng}});
				}
			},
			getNewsList() {
				let data = {
					page: 1,
					limit: 6,
					sort: 'addtime',
					order: 'desc'
				}
				this.$http.get('news/list', {params: data}).then(res => {
					if (res.data.code == 0) {
						this.newsList = res.data.data.list;
					
					}
				});
			},
			getList() {
				let autoSortUrl = "";
				let data = {}
				autoSortUrl = "remaishangpin/autoSort";
				if(localStorage.getItem('frontToken')) {
					autoSortUrl = "remaishangpin/autoSort2";
				}
				data = {
					page: 1,
					limit: 8,
					onshelves: 1,
				}
				this.$http.get(autoSortUrl, {params: data}).then(res => {
					if (res.data.code == 0) {
						this.remaishangpinRecommend = res.data.data.list;
						let options = {"observer":true,"navigation":{"nextEl":".swiper-button-next","prevEl":".swiper-button-prev"},"observeParents":true,"loop":false,"slidesPerView":"3","speed":500,"spaceBetween":30,"autoplay":false}
						options.pagination = {el:'null'}
						if(options.slidesPerView) {
							options.slidesPerView = Number(options.slidesPerView);
						}
						if(options.spaceBetween) {
							options.spaceBetween = Number(options.spaceBetween);
						}
						this.$nextTick(() => {
							new Swiper('#recommendremaishangpin', options)
						})
					}
				});
			
			},
			toDetail(path, item) {
				this.$router.push({path: '/index/' + path, query: {id: item.id}});
			},
			moreBtn(path) {
				this.$router.push({path: '/index/' + path});
			}
		}
	}
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.home-preview {
		margin: 0 auto;
		display: flex;
		width: 100%;
		justify-content: space-between;
		flex-wrap: wrap;
		.search {
			padding: 20px 7%;
			margin: 0;
			background: #f8f8f8;
			display: flex;
			width: 100%;
			justify-content: center;
			align-items: center;
			flex-wrap: wrap;
			height: auto;
			.select {
				margin: 0 10px 0 0;
				.el-select {
					width: 100%;
					/deep/ .el-input__inner {
						border: 1px solid #ddd;
						border-radius: 4px;
						padding: 0 30px 0 10px;
						outline: none;
						color: rgba(64, 158, 255, 1);
						width: 180px;
						font-size: 16px;
						height: 44px;
					}
				}
			}
			.input {
				margin: 0 10px 0 0;
				.el-input {
					width: 100%;
					/deep/ .el-input__inner {
						border: 1px solid #ddd;
						border-radius: 4px;
						padding: 0 10px;
						outline: none;
						color: rgba(64, 158, 255, 1);
						width: 380px;
						font-size: 16px;
						height: 44px;
					}
				}
			}
			.btn {
				padding: 0;
				margin: 0;
				.search_btn {
					border: 0;
					cursor: pointer;
					border-radius: 4px;
					padding: 0 10px;
					margin: 0;
					outline: none;
					color: rgba(255, 255, 255, 1);
					background: rgb(0, 152, 153);
					width: auto;
					font-size: 16px;
					line-height: 44px;
					height: 44px;
					.icon {
						margin: 0 4px 0 0;
						color: rgba(255, 255, 255, 1);
						font-size: 16px;
					}
				}
				.search_btn:hover {
					opacity: 0.5;
				}
			}
		}
		.news {
			padding: 30px 7%;
			margin: 0 auto;
			background: url(http://codegen.caihongy.cn/20250723/a3918109d9704ed88538518adbdf5a83.png) no-repeat center bottom,#f8f8f8;
			width: 100%;
			order: 8;
			.news_title_box {
				margin: 10px auto 20px;
				background: none;
				width: 100%;
				line-height: 54px;
				text-align: center;
				.news_title {
					padding: 10px;
					color: #000;
					background: none;
					font-weight: 600;
					display: block;
					width: 100%;
					font-size: 36px;
					line-height: 1.5;
					text-align: center;
				}
				.news_subhead {
					margin: 0 0 10px;
					color: #fff;
					background: url(http://codegen.caihongy.cn/20250723/9cdd30d2f72e4c27b29604021a3f1c7d.png) no-repeat center top;
					display: block;
					width: 100%;
					font-size: 20px;
					line-height: 36px;
					text-align: center;
				}
			}
			.index-pv1 .animation-box:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, -4px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
				z-index: 1;
			}
			.index-pv1 .animation-box img:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
			}
			.list9 {
				padding: 0;
				margin: 50px 0 0 -10px;
				background: none;
				display: flex;
				width: calc(100% + 20px);
				flex-wrap: wrap;
				height: auto;
				.list-item {
					cursor: pointer;
					border-radius: 20px;
					padding: 20px 20px 30px;
					margin: 0 10px 20px;
					align-content: center;
					background: #fff;
					display: flex;
					width: calc(33.33% - 20px);
					align-items: center;
					position: relative;
					flex-wrap: wrap;
					height: auto;
					.Name {
						overflow: hidden;
						color: #333;
						white-space: nowrap;
						font-weight: 600;
						width: 100%;
						font-size: 18px;
						line-height: 28px;
						text-overflow: ellipsis;
					}
					.desc {
						max-height: 52px;
						margin: 10px 0 30px;
						overflow: hidden;
						color: #666;
						word-break: break-all;
						display: -webkit-box;
						width: 100%;
						font-size: 16px;
						line-height: 26px;
						text-overflow: ellipsis;
						-webkit-box-orient: vertical;
						-webkit-line-clamp: 2;
					}
					.time_item {
						padding: 0;
						margin: 0 15px 0 0;
						.icon {
							margin: 0 2px 0 0;
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.label {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.text {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
					}
					.publisher_item {
						padding: 0;
						margin: 0 15px 0 0;
						.icon {
							margin: 0 2px 0 0;
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.label {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.text {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
					}
					.like_item {
						padding: 0;
						margin: 0 15px 0 0;
						.icon {
							margin: 0 2px 0 0;
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.label {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.text {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
					}
					.collect_item {
						padding: 0;
						margin: 0 15px 0 0;
						.icon {
							margin: 0 2px 0 0;
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.label {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.text {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
					}
					.view_item {
						padding: 0;
						.icon {
							margin: 0 2px 0 0;
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.label {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
						.text {
							color: #666;
							font-size: 12px;
							line-height: 1.5;
						}
					}
					.new9-list-item-identification {
						border-radius: 20px;
						padding: 0 20px;
						margin: 10px 0 0 auto;
						color: #999;
						background: #e3e8eb;
						display: block;
						font-size: 12px;
						line-height: 36px;
					}
				}
			}
			.moreBtn {
				border: 1px solid #dfaa14;
				cursor: pointer;
				border-radius: 60px;
				margin: 20px auto;
				background: none;
				display: block;
				width: 200px;
				line-height: 48px;
				text-align: center;
				.text {
					margin: 0 5px 0 0;
					color: #dfaa14;
					font-size: 16px;
				}
				.icon {
					color: #000;
					background: url(http://codegen.caihongy.cn/20250723/f55723c8f503443d88340b22c03f412a.png) no-repeat center center;
					display: inline-block;
					width: 23px;
					font-size: 14px;
					height: 7px;
				}
			}
		}
		.recommend {
			padding: 50px 7% 40px;
			margin: 0 auto;
			background: url(http://codegen.caihongy.cn/20250723/96263499c4dc46a29f02c5783d0f7198.jpg) no-repeat center top / cover;
			width: 100%;
			order: 1;
			.recommend_title_box {
				margin: 10px auto 20px;
				background: none;
				width: 100%;
				line-height: 54px;
				text-align: center;
				.recommend_title {
					padding: 10px;
					color: #000;
					background: none;
					font-weight: 600;
					display: block;
					width: 100%;
					font-size: 36px;
					line-height: 1.5;
					text-align: center;
				}
				.recommend_subhead {
					margin: 0 0 10px;
					color: #fff;
					background: url(http://codegen.caihongy.cn/20250723/9cdd30d2f72e4c27b29604021a3f1c7d.png) no-repeat center top;
					display: block;
					width: 100%;
					font-size: 20px;
					line-height: 36px;
					text-align: center;
				}
			}
			.index-pv1 .animation-box {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				z-index: initial;
			}
			
			.index-pv1 .animation-box:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, -4px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
				z-index: 1;
			}
			
			.index-pv1 .animation-box img {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
			}
			
			.index-pv1 .animation-box img:hover {
				transform: rotate(0deg) scale(1) skew(0deg, 0deg) translate3d(0px, 0px, 0px);
				-webkit-perspective: 1000px;
				perspective: 1000px;
				transition: 0.3s;
			}
			.list3 {
				.swiper-container {
					padding: 0;
					margin: 40px 0 0;
					background: none;
					width: 100%;
					position: relative;
					height: auto;
					.swiper-slide {
						cursor: pointer;
						border-radius: 20px;
						padding: 20px;
						background: #fff;
						position: relative;
						box-sizing: border-box;
						img{
							object-fit: cover;
							width: 100%;
							height: 360px;
						}
						.Name {
							padding: 0 10px;
							overflow: hidden;
							color: #333;
							white-space: nowrap;
							font-weight: 600;
							width: 100%;
							font-size: 15px;
							line-height: 32px;
							text-overflow: ellipsis;
						}
						.price {
							padding: 0 10px;
							color: #f00;
							font-size: 16px;
							line-height: 1.5;
						}
						.time_item {
							padding: 0 10px;
							.icon {
								margin: 0 2px 0 0;
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.label {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.text {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
						}
						.publisher_item {
							padding: 0 10px;
							.icon {
								margin: 0 2px 0 0;
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.label {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.text {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
						}
						.like_item {
							padding: 0 10px;
							.icon {
								margin: 0 2px 0 0;
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.label {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.text {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
						}
						.collect_item {
							padding: 0 10px;
							.icon {
								margin: 0 2px 0 0;
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.label {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.text {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
						}
						.view_item {
							padding: 0 10px;
							.icon {
								margin: 0 2px 0 0;
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.label {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
							.text {
								color: #666;
								font-size: 12px;
								line-height: 1.5;
							}
						}
					}
					.swiper-button-prev {
						left: 10px;
						right: auto;
					}
					.swiper-button-prev::after {
						color: rgb(64, 158, 255);
					}
					.swiper-button-next {
						left: auto;
						right: 10px;
					}
								
					.swiper-button-next::after {
						color: rgb(64, 158, 255);
					}
				}
			}
			.moreBtn {
				border: 1px solid #dfaa14;
				cursor: pointer;
				border-radius: 60px;
				margin: 40px auto 0;
				background: none;
				display: block;
				width: 200px;
				line-height: 48px;
				text-align: center;
				.text {
					margin: 0 5px 0 0;
					color: #dfaa14;
					font-size: 16px;
				}
				.icon {
					color: #000;
					background: url(http://codegen.caihongy.cn/20250723/f55723c8f503443d88340b22c03f412a.png) no-repeat center center;
					display: inline-block;
					width: 23px;
					font-size: 14px;
					height: 7px;
				}
			}
		}
	}
</style>
